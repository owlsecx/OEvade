from __future__ import annotations

import os
import sys

# ═══════════════════════════════════════════════════════════════
# COLOUR SYSTEM  (auto-disabled when not a tty / --no-color)
# ═══════════════════════════════════════════════════════════════


class _Colours:
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    DIM     = "\033[2m"
    ORANGE  = "\033[38;5;208m"


class _NoColour:
    """Drop-in replacement when colour output is disabled."""
    def __getattr__(self, _: str) -> str:
        return ""


C: _Colours | _NoColour = _Colours()


def _supports_colour() -> bool:
    if os.environ.get("NO_COLOR") or os.environ.get("TERM") == "dumb":
        return False
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()


def color(text: object, clr: str) -> str:
    return f"{clr}{text}{C.RESET}"


def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def pause() -> None:
    try:
        input(color("\n[↩]  Press Enter to return to main menu…", C.YELLOW))
    except EOFError:
        pass


SEP      = color("─" * 66, C.CYAN)
SEP_THIN = color("·" * 66, C.DIM)


# ── Logging helpers ────────────────────────────────────────────────

def _ok(msg: str)    -> None: print(f"  {color('[✔]',     C.GREEN          )}  {msg}")
def _warn(msg: str)  -> None: print(f"  {color('[!]',     C.ORANGE         )}  {msg}")
def _err(msg: str)   -> None: print(f"  {color('[✘]',     C.RED            )}  {msg}")
def _info(msg: str)  -> None: print(f"  {color('[*]',     C.CYAN           )}  {msg}")
def _alert(msg: str) -> None: print(f"  {color('[ALERT]', C.RED + C.BOLD  )}  {msg}")
def _sim(msg: str)   -> None: print(f"  {color('[SIM]',   C.MAGENTA        )}  {msg}")
def _det(msg: str)   -> None: print(f"  {color('[EDR?]',  C.YELLOW         )}  {msg}")
def _head(msg: str)  -> None: print(f"  {color('[INFO]',  C.BLUE           )}  {msg}")
