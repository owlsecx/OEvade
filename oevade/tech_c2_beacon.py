from __future__ import annotations

from datetime import datetime
import base64
import random
import socket
import time

from .colour_design_system import _det, _info, _sim, _warn, color
from .constants import MAX_BEACONS_SAFE, _guard_c2_host
from .data_models import RunConfig, TechniqueResult
from .helpers import _rand_str, _section, _sleep_bar
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE 4 — C2 BEACONING  [T1071 / T1573]
# ═══════════════════════════════════════════════════════════════


_C2_PROFILES = [
    ("Cobalt Strike default",   "application/octet-stream",  "GET /jquery.min.js"),
    ("Meterpreter reverse TCP", "application/x-www-form-url","POST /pki/crl"),
    ("Sliver HTTPS",            "text/html",                 "GET /index.htm"),
    ("Brute Ratel C4",          "image/png",                 "GET /favicon.ico"),
    ("Custom HTTPS beacon",     "application/json",          "POST /api/v1/health"),
]

def sim_c2_beacon(log: RunLog, cfg: RunConfig) -> TechniqueResult:
    _section(f"ENCRYPTED C2 BEACONING  [T1071 / T1573]")
    t0 = time.monotonic()

    host, port, count = cfg.host, cfg.port, cfg.beacon_count

    profile_name, content_type, uri = random.choice(_C2_PROFILES)
    session_id = _rand_str(20)
    aes_key    = _rand_str(32)          # simulated key — never used for crypto

    _info(f"Target     : {color(f'{host}:{port}', cds.C.WHITE)}")
    _info(f"Profile    : {color(profile_name, cds.C.ORANGE)}")
    _info(f"URI        : {color(uri, cds.C.DIM)}")
    _info(f"Content-T  : {color(content_type, cds.C.DIM)}")
    _info(f"Session    : {color(session_id, cds.C.DIM)}")
    _info(f"Beacons    : {color(str(count), cds.C.WHITE)}")
    print()

    host = _guard_c2_host(host, getattr(cfg, "unsafe_external", False))
    count = min(max(1, count), MAX_BEACONS_SAFE)

    if getattr(cfg, "dry_run", True):
        _warn("DRY-RUN active — no TCP sockets opened (safe default)")

    sent = 0
    for i in range(1, count + 1):
        jitter  = random.uniform(0.3, 1.2) if getattr(cfg, "dry_run", True) else random.uniform(2.5, 8.0)
        payload = (f"BEACON|{session_id}|{i}|"
                   f"{datetime.now().isoformat()}|key={aes_key[:8]}")
        encoded = base64.b64encode(payload.encode()).decode()

        connected = False
        if getattr(cfg, "dry_run", True):
            status = color("[DRY-RUN — not sent]", cds.C.YELLOW)
            result_tag = "DRY_RUN"
        else:
            try:
                with socket.create_connection((host, port), timeout=1.5) as s:
                    s.sendall(encoded.encode())
                connected = True
                sent += 1
            except OSError:
                pass
            status = (color("[SENT]",              cds.C.GREEN)
                      if connected
                      else color("[NO LISTENER — expected]", cds.C.DIM))
            result_tag = "SENT" if connected else "NO_LISTENER"

        _sim(f"Beacon {i:02}/{count}  {status}"
             f"  jitter={jitter:.1f}s"
             f"  {color(encoded[:36] + '…', cds.C.DIM)}")

        log.add("C2 Beacon",
                f"Beacon {i} → {host}:{port}",
                result_tag,
                f"jitter={jitter:.1f}s  profile={profile_name}")

        if i < count:
            _sleep_bar(jitter, f"jitter {i}/{count}", quiet=cfg.quiet)

    _det("EDR/NDR should flag: periodic encrypted outbound · jitter pattern · "
         "known C2 URI profiles")

    elapsed = round(time.monotonic() - t0, 3)
    r = TechniqueResult(
        name     = "C2 Beaconing",
        mitre_id = "T1071/T1573",
        passed   = True,
        events   = count,
        summary  = f"{count} beacons → {host}:{port}  sent={sent}  "
                   f"profile={profile_name}",
        elapsed  = elapsed,
    )
    log.add_result(r)
    return r
