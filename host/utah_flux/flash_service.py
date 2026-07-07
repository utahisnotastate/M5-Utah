from __future__ import annotations

import logging
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Callable

from .hardware_matrix import scan_for_utah_core

logger = logging.getLogger("utah_flux.flash_service")

LogCallback = Callable[[str, str], None]  # (level, message)


class FlashService:
    """One-click CoreS3 firmware flash via PlatformIO (no terminal for the user)."""

    def __init__(self, repo_root: Path) -> None:
        self.repo_root = repo_root.resolve()
        self.firmware_dir = self.repo_root / "firmware"
        self._thread: threading.Thread | None = None
        self._running = False
        self._last_error: str | None = None
        self._last_ok = False

    @property
    def busy(self) -> bool:
        return self._running

    @property
    def last_result(self) -> dict[str, object]:
        return {"ok": self._last_ok, "error": self._last_error, "busy": self._running}

    def detect_port(self) -> str | None:
        return scan_for_utah_core()

    def start_flash(
        self,
        *,
        port: str | None = None,
        on_log: LogCallback | None = None,
        on_done: Callable[[bool, str | None], None] | None = None,
        release_matrix: Callable[[], None] | None = None,
    ) -> bool:
        if self._running:
            return False

        target_port = port or self.detect_port()
        if not target_port:
            msg = "No M5Stack / ESP32-S3 found. Plug in USB (VID 303A) and try again."
            self._last_error = msg
            if on_log:
                on_log("error", msg)
            return False

        self._running = True
        self._last_ok = False
        self._last_error = None

        def _emit(level: str, message: str) -> None:
            logger.info("[%s] %s", level, message)
            if on_log:
                on_log(level, message)

        def _worker() -> None:
            try:
                if release_matrix:
                    release_matrix()
                    time.sleep(0.5)

                _emit("info", f"Flash starting on {target_port}…")
                _emit("info", "If upload fails: hold LEFT button, tap RESET, release, then flash again.")

                if not self.firmware_dir.is_dir():
                    raise RuntimeError(f"firmware folder missing: {self.firmware_dir}")

                cmd = [
                    sys.executable,
                    "-m",
                    "platformio",
                    "run",
                    "-e",
                    "m5stack-cores3",
                    "-t",
                    "upload",
                    "--upload-port",
                    target_port,
                ]
                proc = subprocess.Popen(
                    cmd,
                    cwd=str(self.firmware_dir),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    bufsize=1,
                )
                assert proc.stdout is not None
                for line in proc.stdout:
                    text = line.rstrip()
                    if text:
                        level = "error" if "error" in text.lower() or "failed" in text.lower() else "info"
                        _emit(level, text)

                code = proc.wait()
                if code == 0:
                    self._last_ok = True
                    _emit("ok", "Firmware flash complete. Device is rebooting.")
                else:
                    self._last_error = f"PlatformIO exited with code {code}"
                    _emit("error", self._last_error)
            except FileNotFoundError:
                self._last_error = (
                    "PlatformIO not installed. Run Install Utah Studio.bat once, "
                    "or: pip install platformio"
                )
                _emit("error", self._last_error)
            except Exception as exc:
                self._last_error = str(exc)
                _emit("error", self._last_error)
            finally:
                self._running = False
                if on_done:
                    on_done(self._last_ok, self._last_error)

        self._thread = threading.Thread(target=_worker, daemon=True)
        self._thread.start()
        return True
