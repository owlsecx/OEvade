from __future__ import annotations

import sys

from .colour_design_system import clear, color
from .constants import EXIT_INT, SITE
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# SIGNAL HANDLER
# ═══════════════════════════════════════════════════════════════


def _handle_sigint(sig, frame):  # noqa: ANN001
    clear()
    print(color(f"\n  [!] OEvade interrupted.  {SITE}\n", cds.C.YELLOW))
    sys.exit(EXIT_INT)
