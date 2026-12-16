from __future__ import annotations

from .banner import banner
from .colour_design_system import color, pause
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# HELP SCREEN
# ═══════════════════════════════════════════════════════════════


_HELP_BOX = """
  ╔════════════════════════════════════════════════════════════╗
  ║                    OEvade — HELP                           ║
  ╠════════════════════════════════════════════════════════════╣
  ║                                                            ║
  ║  PURPOSE                                                   ║
  ║  OEvade simulates advanced evasion techniques to test      ║
  ║  EDR behavioural rules and blue team detection quality.    ║
  ║  All simulations are NON-DESTRUCTIVE.                      ║
  ║                                                            ║
  ║  TECHNIQUES                        MITRE ATT&CK            ║
  ║  1  AMSI Bypass                    T1562.001               ║
  ║  2  ETW Tampering                  T1562.006               ║
  ║  3  Obfuscation                    T1027                   ║
  ║  4  C2 Beaconing                   T1071 / T1573           ║
  ║  5  Sleep Masking                  T1497.003               ║
  ║  6  Indirect Syscalls              T1055.004               ║
  ║  7  Process Injection              T1055                   ║
  ║  8  Credential Access              T1003                   ║
  ║  9  Token Manipulation             T1134                   ║
  ║  A  Full Evasion Chain             all above               ║
  ║                                                            ║
  ║  CLI FLAGS                                                 ║
  ║  --run <key>     Run technique directly (1-9 or A)         ║
  ║  --host <ip>     C2 host for beaconing                     ║
  ║  --port <port>   C2 port for beaconing                     ║
  ║  --count <n>     Beacon count                              ║
  ║  --sleep <s>     Sleep masking duration (seconds)          ║
  ║  --output <dir>  Report output directory                   ║
  ║  --json          Also write JSON report                    ║
  ║  --quiet         Suppress progress bars                    ║
  ║  --no-color      Disable ANSI colour output                ║
  ║  --list          List all techniques and exit              ║
  ║                                                            ║
  ║  WHAT IS NEVER DONE                                        ║
  ║  • No real payloads are executed                           ║
  ║  • No real memory is written to live processes             ║
  ║  • No real system API calls made destructively             ║
  ║  • C2 beacon only attempts loopback — no real C2           ║
  ║  • No real credentials, tokens, or hives are accessed      ║
  ║                                                            ║
  ╚════════════════════════════════════════════════════════════╝
"""

def show_help() -> None:
    banner(show_sysinfo=False)
    print(color(_HELP_BOX, cds.C.CYAN))
    pause()
