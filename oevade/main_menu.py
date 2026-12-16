from __future__ import annotations

import sys
import time

from .action_wrapper import run_full_chain, run_technique
from .banner import banner
from .colour_design_system import SEP, _info, _ok, _warn, clear, color
from .constants import EXIT_OK, SAFE_DEFAULT_HOST, SITE, VERSION
from .data_models import RunConfig
from .detection_gap import action_detection_gap
from .help_screen import show_help
from .technique_registry import FULL_KEY, TECHNIQUES, TECH_MAP
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# MAIN MENU
# ═══════════════════════════════════════════════════════════════


def main_menu(cfg: RunConfig) -> None:
    while True:
        banner()

        max_name  = max(len(t.name) for t in TECHNIQUES)
        max_mitre = max(len(t.mitre_id) for t in TECHNIQUES)

        for t in TECHNIQUES:
            k_c = color(f"[{t.key}]", cds.C.GREEN)
            n_c = color(t.name, cds.C.WHITE)
            m_c = color(t.mitre_id, cds.C.CYAN)
            d_c = color(t.desc, cds.C.DIM)
            print(f"  {k_c}  {n_c:<{max_name}}  "
                  f"{m_c:<{max_mitre + 2}}  {d_c}")

        print()
        print(f"  {color('[A]', cds.C.MAGENTA)}  "
              f"{color('Full Evasion Chain', cds.C.MAGENTA):<{max_name}}"
              f"  {color('─ run all 9 techniques sequentially', cds.C.DIM)}")
        print()
        print(f"  {color('[G]', cds.C.BLUE)}  Detection Gap Report  "
              f"{color('─ MITRE coverage worksheet for blue team', cds.C.DIM)}")
        _dry_lbl = "ON" if cfg.dry_run else "OFF"
        print(f"  {color('[D]', cds.C.BLUE)}  Toggle dry-run       "
              f"{color('─ currently: ' + _dry_lbl, cds.C.DIM)}")
        print()
        print(f"  {color('[H]', cds.C.YELLOW)}  Help     "
              f"  {color('[X]', cds.C.RED)}  Exit")
        print()
        print(SEP)
        _info(f"Safety: dry-run={'ON' if cfg.dry_run else 'OFF'}  "
              f"C2 default={SAFE_DEFAULT_HOST}  external={cfg.unsafe_external}")

        choice = input(color("[»] Select: ", cds.C.CYAN)).strip().upper()

        if choice in TECH_MAP:
            run_technique(TECH_MAP[choice], cfg)
        elif choice == FULL_KEY:
            run_full_chain(cfg)
        elif choice == "G":
            action_detection_gap(cfg)
        elif choice == "D":
            cfg.dry_run = not cfg.dry_run
            _ok(f"Dry-run now {'ON' if cfg.dry_run else 'OFF'}")
            time.sleep(0.6)
        elif choice == "H":
            show_help()
        elif choice in ("X", "Q", "0", "EXIT", "QUIT"):
            clear()
            print(color(f"\n  [✔] OEvade {VERSION} closed.  {SITE}\n",
                        cds.C.CYAN))
            sys.exit(EXIT_OK)
        else:
            _warn("Invalid choice — press H for help.")
            time.sleep(0.5)
