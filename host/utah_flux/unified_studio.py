from __future__ import annotations

import asyncio
import json
import logging
import webbrowser
from pathlib import Path
from typing import Any

from .bricks import catalog_for_api
from .compiler import compile_flux_document, compile_project
from .flash_service import FlashService
from .hardware_matrix import HardwareMatrix
from .project import FluxProject
from .templates import get_template, list_templates
from .utahclaw_daemon import ERROR_PATTERN, vibe_code_agent
from .watchdog_service import WatchdogService

logger = logging.getLogger("utah_flux.unified")

REPO_ROOT = Path(__file__).resolve().parents[2]
STATIC_DIR = Path(__file__).parent / "static"
UNIFIED_DIR = STATIC_DIR / "unified"
BUILD_HTML = STATIC_DIR / "index.html"
PORT = 8780

_hub_clients: list[Any] = []


def _repo_root() -> Path:
    return REPO_ROOT


async def _broadcast(event: dict[str, Any]) -> None:
    dead: list[Any] = []
    payload = json.dumps(event)
    for ws in list(_hub_clients):
        try:
            await ws.send_text(payload)
        except Exception:
            dead.append(ws)
    for ws in dead:
        if ws in _hub_clients:
            _hub_clients.remove(ws)


def create_app(repo_root: Path | None = None):
    try:
        from fastapi import FastAPI, WebSocket
        from fastapi.responses import HTMLResponse, JSONResponse
        from fastapi.staticfiles import StaticFiles
    except ImportError as exc:
        raise RuntimeError("pip install -e 'host[studio]'") from exc

    root = (repo_root or _repo_root()).resolve()
    projects_dir = root / "projects"

    app = FastAPI(title="Utah Studio", version="0.8.6")
    matrix = HardwareMatrix(registry_path=root / "registry" / "units.json")
    flash = FlashService(root)
    watchdog = WatchdogService(
        projects_dir,
        push_intent=lambda intent: matrix.push_intent_json(intent),
        compile_document=compile_flux_document,
    )
    main_loop: asyncio.AbstractEventLoop | None = None

    def _matrix_connected() -> bool:
        return matrix.serial_conn is not None and getattr(matrix.serial_conn, "is_open", False)

    def _schedule(event: dict[str, Any]) -> None:
        if main_loop and main_loop.is_running():
            asyncio.run_coroutine_threadsafe(_broadcast(event), main_loop)

    @app.on_event("startup")
    async def on_startup() -> None:
        nonlocal main_loop
        main_loop = asyncio.get_running_loop()

    @app.get("/")
    async def unified_home():
        index = UNIFIED_DIR / "index.html"
        if index.is_file():
            return HTMLResponse(content=index.read_text(encoding="utf-8"))
        return HTMLResponse("<h1>Utah Studio</h1><p>static/unified/index.html missing</p>")

    if UNIFIED_DIR.is_dir():
        app.mount("/assets", StaticFiles(directory=str(UNIFIED_DIR)), name="unified-assets")
    if STATIC_DIR.is_dir():
        app.mount("/build-static", StaticFiles(directory=str(STATIC_DIR)), name="build-static")

    @app.get("/build")
    @app.get("/build/")
    async def build_studio():
        if BUILD_HTML.is_file():
            html = BUILD_HTML.read_text(encoding="utf-8")
            html = html.replace('href="app.css"', 'href="/build-static/app.css"')
            html = html.replace('src="app.js"', 'src="/build-static/app.js"')
            return HTMLResponse(content=html)
        return HTMLResponse("<p>Build studio unavailable</p>")

    @app.get("/api/status")
    async def api_status():
        return {
            "ok": True,
            "app": "utah-studio",
            "version": "0.8.6",
            "linked": _matrix_connected(),
            "port": matrix.active_port,
            "units": matrix.connected_units,
            "watchdog": watchdog.active,
            "watchdog_last": watchdog.last_file,
            "flash": flash.last_result,
            "projects_dir": str(projects_dir),
        }

    @app.get("/api/bricks")
    async def api_bricks():
        return {"bricks": catalog_for_api()}

    @app.get("/api/templates")
    async def api_templates():
        return {"templates": list_templates()}

    @app.get("/api/templates/{template_id}")
    async def api_template(template_id: str):
        project = get_template(template_id)
        if project is None:
            return JSONResponse({"error": "template_not_found"}, status_code=404)
        return {"project": project}

    @app.post("/api/compile")
    async def api_compile(payload: dict[str, Any]):
        project = FluxProject.from_dict(payload.get("project", {}))
        result = compile_project(project)
        return JSONResponse(result, status_code=200 if result.get("ok") else 400)

    @app.get("/api/projects")
    async def api_projects():
        projects_dir.mkdir(parents=True, exist_ok=True)
        files = sorted(
            p.name
            for p in projects_dir.iterdir()
            if p.is_file() and (p.name.endswith(".flux.json") or p.name.endswith(".flux"))
        )
        return {"projects": files}

    @app.post("/api/deploy")
    async def api_deploy(payload: dict[str, Any]):
        name = str(payload.get("file", "")).strip()
        if not name or "/" in name or "\\" in name:
            return JSONResponse({"ok": False, "error": "invalid_file"}, status_code=400)
        path = projects_dir / name
        if not path.is_file():
            return JSONResponse({"ok": False, "error": "not_found"}, status_code=404)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if "bricks" in data or "nodes" in data:
                result = compile_flux_document(data)
                if not result.get("ok"):
                    return JSONResponse(result, status_code=400)
                data = result.get("intent", data)
            if not _matrix_connected():
                matrix.connect()
            matrix.push_intent_json(data)
            return {"ok": True, "file": name}
        except Exception as exc:
            return JSONResponse({"ok": False, "error": str(exc)}, status_code=500)

    @app.post("/api/connect")
    async def api_connect():
        ok = matrix.connect()
        await _broadcast({"type": "link", "linked": ok, "port": matrix.active_port})
        return {"ok": ok, "port": matrix.active_port}

    @app.post("/api/disconnect")
    async def api_disconnect():
        matrix.disconnect()
        return {"ok": True}

    @app.post("/api/flash")
    async def api_flash(payload: dict[str, Any] | None = None):
        payload = payload or {}
        port = payload.get("port")

        def on_log(level: str, message: str) -> None:
            _schedule({"type": "flash_log", "level": level, "message": message})

        def on_done(ok: bool, error: str | None) -> None:
            _schedule({"type": "flash_done", "ok": ok, "error": error})

        started = flash.start_flash(
            port=str(port) if port else None,
            on_log=on_log,
            on_done=on_done,
            release_matrix=matrix.disconnect,
        )
        if not started and flash.busy:
            return JSONResponse({"ok": False, "error": "flash_busy"}, status_code=409)
        if not started:
            return JSONResponse({"ok": False, "error": flash.last_result.get("error")}, status_code=400)
        return {"ok": True, "message": "Flash started"}

    @app.post("/api/watchdog")
    async def api_watchdog(payload: dict[str, Any]):
        enable = bool(payload.get("enable", True))

        def on_log(message: str) -> None:
            _schedule({"type": "watchdog_log", "message": message})

        if enable:
            if not _matrix_connected():
                matrix.connect()
            watchdog.set_log_callback(on_log)
            try:
                watchdog.start()
            except RuntimeError as exc:
                return JSONResponse({"ok": False, "error": str(exc)}, status_code=500)
        else:
            watchdog.stop()
        return {"ok": True, "active": watchdog.active}

    @app.websocket("/ws/hub")
    async def ws_hub(websocket: WebSocket):
        await websocket.accept()
        _hub_clients.append(websocket)
        try:
            if _matrix_connected():
                await websocket.send_text(
                    json.dumps({"type": "link", "linked": True, "port": matrix.active_port})
                )
            else:
                await websocket.send_text(json.dumps({"type": "link", "linked": False}))

            async def serial_loop() -> None:
                while True:
                    line = matrix.readline_text()
                    if line:
                        discovery = matrix.ingest_line(line)
                        if discovery is not None:
                            await _broadcast({"type": "discovery", "data": discovery})
                        else:
                            await _broadcast({"type": "serial", "data": line})

                        if ERROR_PATTERN.search(line):
                            await _broadcast(
                                {"type": "agent", "data": f"Auto-healing: {line[:160]}"}
                            )
                            try:
                                await vibe_code_agent(matrix, line, is_error=True)
                                await _broadcast({"type": "agent", "data": "Patch deployed."})
                            except Exception as exc:
                                await _broadcast({"type": "agent", "data": f"Heal failed: {exc}"})
                    await asyncio.sleep(0.02)

            async def gui_loop() -> None:
                while True:
                    raw = await websocket.receive_text()
                    payload = json.loads(raw)
                    msg_type = payload.get("type")
                    if msg_type == "vibe_request":
                        await _broadcast({"type": "agent", "data": "Thinking…"})
                        try:
                            if not _matrix_connected():
                                matrix.connect()
                            code = await vibe_code_agent(matrix, str(payload.get("intent", "")))
                            await _broadcast({"type": "agent", "data": f"Deployed:\n{code}"})
                        except Exception as exc:
                            await _broadcast({"type": "agent", "data": f"Vibe failed: {exc}"})
                    elif msg_type == "connect":
                        ok = matrix.connect()
                        await _broadcast({"type": "link", "linked": ok, "port": matrix.active_port})
                    elif msg_type == "ping":
                        await websocket.send_text(json.dumps({"type": "pong"}))

            await asyncio.gather(serial_loop(), gui_loop())
        except Exception as exc:
            logger.debug("hub websocket closed: %s", exc)
        finally:
            if websocket in _hub_clients:
                _hub_clients.remove(websocket)

    return app


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    try:
        import uvicorn
    except ImportError as exc:
        raise RuntimeError("pip install -e 'host[studio]'") from exc

    url = f"http://127.0.0.1:{PORT}"
    webbrowser.open(url)
    uvicorn.run(create_app(), host="127.0.0.1", port=PORT)


if __name__ == "__main__":
    main()
