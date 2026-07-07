from __future__ import annotations

import json
import logging
import threading
import time
from pathlib import Path
from typing import Any, Callable

logger = logging.getLogger("utah_flux.watchdog_service")

LogCallback = Callable[[str], None]


class WatchdogService:
    """Auto-deploy when `.flux.json` files change in `projects/`."""

    def __init__(
        self,
        projects_dir: Path,
        *,
        push_intent: Callable[[dict[str, Any]], None],
        compile_document: Callable[[dict[str, Any]], dict[str, Any]] | None = None,
    ) -> None:
        self.projects_dir = projects_dir.resolve()
        self._push_intent = push_intent
        self._compile_document = compile_document
        self._observer: Any = None
        self._active = False
        self._last_file: str | None = None
        self._on_log: LogCallback | None = None

    @property
    def active(self) -> bool:
        return self._active

    @property
    def last_file(self) -> str | None:
        return self._last_file

    def set_log_callback(self, callback: LogCallback | None) -> None:
        self._on_log = callback

    def _log(self, message: str) -> None:
        logger.info(message)
        if self._on_log:
            self._on_log(message)

    def _deploy_file(self, path: Path) -> None:
        if path.suffix.lower() not in (".json",) and not path.name.endswith(".flux.json"):
            if not str(path).endswith(".flux"):
                return
        for attempt in range(5):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                break
            except (OSError, json.JSONDecodeError):
                time.sleep(0.15)
        else:
            self._log(f"Could not read {path.name}")
            return

        if self._compile_document and ("nodes" in data or "bricks" in data):
            result = self._compile_document(data)
            if not result.get("ok"):
                self._log(f"Compile error: {result.get('errors')}")
                return
            intent = result.get("intent")
            if isinstance(intent, dict):
                data = intent

        try:
            self._push_intent(data)
            self._last_file = path.name
            self._log(f"Deployed {path.name} to hardware")
        except Exception as exc:
            self._log(f"Deploy failed: {exc}")

    def start(self) -> bool:
        if self._active:
            return True
        try:
            from watchdog.events import FileSystemEventHandler
            from watchdog.observers import Observer
        except ImportError as exc:
            raise RuntimeError("pip install watchdog") from exc

        self.projects_dir.mkdir(parents=True, exist_ok=True)
        service = self

        class Handler(FileSystemEventHandler):
            def __init__(self) -> None:
                self._last = 0.0

            def on_modified(self, event: Any) -> None:
                self._trigger(event)

            def on_created(self, event: Any) -> None:
                self._trigger(event)

            def _trigger(self, event: Any) -> None:
                if getattr(event, "is_directory", False):
                    return
                src = Path(str(event.src_path))
                if not (src.name.endswith(".flux.json") or src.name.endswith(".flux")):
                    return
                now = time.time()
                if now - self._last < 0.5:
                    return
                self._last = now
                service._deploy_file(src)

        self._observer = Observer()
        self._observer.schedule(Handler(), str(self.projects_dir), recursive=False)
        self._observer.start()
        self._active = True
        self._log(f"Watching {self.projects_dir}")
        return True

    def stop(self) -> None:
        if self._observer:
            self._observer.stop()
            self._observer.join(timeout=2)
            self._observer = None
        self._active = False
        self._log("Watchdog stopped")
