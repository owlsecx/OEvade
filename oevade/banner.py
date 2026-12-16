from __future__ import annotations

import platform

from .colour_design_system import SEP, clear, color
from .constants import DEV, SITE, VERSION
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# BANNER
# ═══════════════════════════════════════════════════════════════


_ASCII = r"""
  ██████╗ ███████╗██╗   ██╗ █████╗ ██████╗ ███████╗
 ██╔═══██╗██╔════╝██║   ██║██╔══██╗██╔══██╗██╔════╝
 ██║   ██║█████╗  ██║   ██║███████║██║  ██║█████╗
 ██║   ██║██╔══╝  ╚██╗ ██╔╝██╔══██║██║  ██║██╔══╝
 ╚██████╔╝███████╗ ╚████╔╝ ██║  ██║██████╔╝███████╗
  ╚═════╝ ╚══════╝  ╚═══╝  ╚═╝  ╚═╝╚═════╝ ╚══════╝"""


def banner(show_sysinfo: bool = True) -> None:
    clear()
    print(color(_ASCII, cds.C.CYAN))
    print(
        color("  OEvade", cds.C.MAGENTA) +
        color(f"  —  EDR Evasion Detection Tester  {VERSION}", cds.C.WHITE))
    print(
        color(f"  {DEV}", cds.C.CYAN) +
        color(f"  ·  {SITE}", cds.C.CYAN))
    if show_sysinfo:
        _sys = f"{platform.system()} {platform.release()} ({platform.machine()})"
        print(color(f"  System: {_sys}", cds.C.DIM))
    print(SEP)
    print(color(
        "  ⚠  NON-DESTRUCTIVE SIMULATIONS ONLY  ·  AUTHORISED USE ONLY",
        cds.C.ORANGE + cds.C.BOLD))
    print(SEP)
