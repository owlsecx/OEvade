from __future__ import annotations

from pathlib import Path
import ipaddress

from .colour_design_system import _warn

# ═══════════════════════════════════════════════════════════════
# CONSTANTS & SAFETY GUARDS
# ═══════════════════════════════════════════════════════════════


TOOL       = "OEvade"
VERSION    = "v1.0"
DEV        = "khaled.s.haddad"
SITE       = "owlsec.org"
YEAR       = "2026"

REPORT_DIR = Path("oevade_reports")

# ── Safety defaults (localhost / private only) ─────────────────
SAFE_DEFAULT_HOST = "127.0.0.1"
MAX_BEACONS_SAFE  = 20
MAX_SLEEP_SAFE    = 120


def _is_private_or_localhost(host: str) -> bool:
    h = (host or "").strip().lower()
    if h in ("localhost", "127.0.0.1", "::1", "0.0.0.0"):
        return True
    try:
        ip = ipaddress.ip_address(h)
        return bool(ip.is_private or ip.is_loopback or ip.is_link_local)
    except ValueError:
        # Hostnames other than localhost are treated as external
        return h.endswith(".local") or h.endswith(".localhost")


def _guard_c2_host(host: str, unsafe_external: bool = False) -> str:
    """Enforce localhost/private default; require explicit override for external."""
    host = (host or SAFE_DEFAULT_HOST).strip() or SAFE_DEFAULT_HOST
    if _is_private_or_localhost(host):
        return host
    if not unsafe_external:
        _warn(f"External C2 host blocked: {host!r} — using {SAFE_DEFAULT_HOST}")
        _warn("Pass --unsafe-external (CLI) or confirm in menu to allow private-lab peers only after ack.")
        return SAFE_DEFAULT_HOST
    _warn(f"External C2 host allowed after explicit --unsafe-external: {host}")
    return host


EXIT_OK    = 0
EXIT_ERR   = 1
EXIT_INT   = 130
