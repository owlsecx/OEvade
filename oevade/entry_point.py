from __future__ import annotations

from pathlib import Path
import logging
import os
import signal

from .cli import _headless_run, _print_list, build_parser
from .colour_design_system import _NoColour, _supports_colour
from .constants import EXIT_OK, MAX_BEACONS_SAFE, MAX_SLEEP_SAFE, _guard_c2_host
from .data_models import RunConfig
from .detection_gap import action_detection_gap
from .main_menu import main_menu
from .signal_handler import _handle_sigint
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# ENTRY POINT
# ═══════════════════════════════════════════════════════════════


def main() -> int:

    signal.signal(signal.SIGINT, _handle_sigint)
    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, _handle_sigint)

    parser = build_parser()
    args   = parser.parse_args()

    # Colour setup
    if args.no_color or not _supports_colour():
        cds.C = _NoColour()  # type: ignore[assignment]

    # Logging setup
    logging.basicConfig(
        level   = logging.DEBUG if os.environ.get("OEVADE_DEBUG") else logging.WARNING,
        format  = "%(levelname)s  %(message)s",
    )

    # Build run config
    dry = True
    if getattr(args, "live_sim", False):
        dry = False
    elif getattr(args, "dry_run", None) is True:
        dry = True

    cfg = RunConfig(
        host            = _guard_c2_host(args.host, args.unsafe_external),
        port            = args.port,
        beacon_count    = min(max(1, args.count), MAX_BEACONS_SAFE),
        sleep_dur       = min(max(1, args.sleep), MAX_SLEEP_SAFE),
        quiet           = args.quiet,
        no_color        = args.no_color,
        json_out        = args.json,
        dry_run         = dry,
        unsafe_external = args.unsafe_external,
        output_dir      = Path(args.output),
    )

    # --list
    if args.list:
        _print_list()
        return EXIT_OK

    if getattr(args, "gap_report", False):
        action_detection_gap(cfg)
        return EXIT_OK

    # --run (headless / scripted mode)
    if args.run:
        return _headless_run(args.run.upper(), cfg)

    # Interactive menu
    try:
        main_menu(cfg)
    except KeyboardInterrupt:
        _handle_sigint(None, None)

    return EXIT_OK
