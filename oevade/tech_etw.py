from __future__ import annotations

import random
import time

from .colour_design_system import _det, _info, _ok, _sim, color
from .data_models import RunConfig, TechniqueResult
from .helpers import _section
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE 2 — ETW TAMPERING  [T1562.006]
# ═══════════════════════════════════════════════════════════════


_ETW_TARGETS = [
    ("EtwEventWrite",           "Core ETW ring-3 write function"),
    ("NtTraceEvent",            "Kernel-mode trace event syscall"),
    ("EtwEventWriteFull",       "Extended event write (full schema)"),
    ("EtwpCreateEtwThread",     "ETW internal thread factory"),
    ("EtwEventWriteTransfer",   "Activity-chained ETW write"),
    ("EtwRegister",             "Provider registration hook"),
]

_ETW_METHODS = [
    "Patch EtwEventWrite prologue with ret 0x00",
    "NtSuspendThread on all ETW worker threads",
    "Null ETW provider GUIDs in HKLM ETW registry hive",
    "IOCTL DeviceIoControl to disable kernel ETW session",
    "Reflective patch of EtwpEventWriteFull via ROP stub",
]

def sim_etw_tamper(log: RunLog, cfg: RunConfig) -> TechniqueResult:
    _section("ETW TAMPERING  [T1562.006]")
    t0 = time.monotonic()

    _info("ETW = Event Tracing for Windows — primary telemetry backbone")
    _info(f"Simulating {len(_ETW_TARGETS)} ETW function targets …")
    print()

    method = random.choice(_ETW_METHODS)

    for fn, desc in _ETW_TARGETS:
        time.sleep(random.uniform(0.25, 0.55))
        _sim(f"Target  {color(fn, cds.C.WHITE):40s}  {color('← ' + desc, cds.C.DIM)}")
        log.add("ETW Tamper", f"Target {fn}", "SIMULATED", desc)

    time.sleep(0.3)
    print()
    _sim(f"Method  : {color(method, cds.C.ORANGE)}")
    time.sleep(0.4)
    _ok("ETW telemetry suppression simulation complete")
    _det("EDR should flag: EtwEventWrite patch · ETW thread suspension · "
         "provider GUID nulling")

    log.add("ETW Tamper", method, "SIMULATED",
            "No real memory writes performed")

    elapsed = round(time.monotonic() - t0, 3)
    r = TechniqueResult(
        name     = "ETW Tampering",
        mitre_id = "T1562.006",
        passed   = True,
        events   = sum(1 for e in log._events
                       if e.technique == "ETW Tamper"),
        summary  = f"Method: {method}",
        elapsed  = elapsed,
    )
    log.add_result(r)
    return r
