"""Which build this process is compiling.

GitHub Pages sets ``REFLEX_FRONTEND_PATH=/Plato12`` and gets a static frontend.
Local ``reflex run`` leaves that variable unset and keeps the Python backend.
"""

import os

STATIC = bool(os.environ.get("REFLEX_FRONTEND_PATH", "").strip("/"))
