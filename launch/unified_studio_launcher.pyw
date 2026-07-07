"""Double-click launcher for Utah Studio (unified GUI, no terminal)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "host"))

from utah_flux.unified_studio import main  # noqa: E402

if __name__ == "__main__":
    main()
