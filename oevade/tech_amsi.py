from __future__ import annotations

import base64
import random
import time

from .colour_design_system import _det, _info, _sim, _warn, color
from .data_models import RunConfig, TechniqueResult
from .helpers import _rand_str, _section
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE 1 — AMSI BYPASS  [T1562.001]
# ═══════════════════════════════════════════════════════════════


_AMSI_SYMBOLS = [
    "AmsiScanBuffer",
    "amsiContext",
    "AmsiInitialize",
    "AmsiOpenSession",
    "AmsiScanString",
    "AmsiCloseSession",
    "AmsiUninitialize",
]

_AMSI_METHODS = [
    "Patching return value to AMSI_RESULT_CLEAN (0x1)",
    "Overwriting AmsiScanBuffer with near-ret stub",
    "Corrupting amsiContext magic header",
    "Memory-patching via VirtualProtect RWX flip",
    "COM IAmsiStream interface hijack",
    "AMSI provider DLL path redirection",
]

def sim_amsi_bypass(log: RunLog, cfg: RunConfig) -> TechniqueResult:
    _section("AMSI BYPASS  [T1562.001]")
    t0 = time.monotonic()

    _info("AMSI = Anti-Malware Scan Interface — user-mode EDR hook point")
    _info(f"Simulating symbol resolution for {len(_AMSI_SYMBOLS)} AMSI exports …")
    print()

    method = random.choice(_AMSI_METHODS)

    for sym in _AMSI_SYMBOLS:
        time.sleep(random.uniform(0.15, 0.35))
        _sim(f"Resolve   {color(sym, cds.C.WHITE)}")
        log.add("AMSI Bypass", f"Resolve {sym}",
                "SIMULATED", "PEB walk → LDR_DATA_TABLE_ENTRY → EAT lookup")

    time.sleep(0.3)
    print()
    _sim(f"Method    : {color(method, cds.C.ORANGE)}")

    enc_marker = base64.b64encode(
        b"OEvade-AMSI-" + _rand_str(8).encode()).decode()
    _sim(f"Marker    : {color(enc_marker[:48] + '…', cds.C.DIM)}")

    enc_ps = base64.b64encode(
        b"Write-Host 'OEvade: AMSI bypass indicator'").decode()
    _sim(f"PS -enc   : {color(enc_ps[:48] + '…', cds.C.DIM)}")
    _warn("NOT executed — indicator pattern only")

    log.add("AMSI Bypass", "Obfuscated PS payload",
            "SIMULATED (not executed)",
            f"base64 prefix: {enc_ps[:24]}…")
    log.add("AMSI Bypass", method, "SIMULATED",
            "No real memory writes performed")

    _det("EDR should flag: AmsiScanBuffer patch · encoded PS · AMSI bypass flags")

    elapsed = round(time.monotonic() - t0, 3)
    r = TechniqueResult(
        name     = "AMSI Bypass",
        mitre_id = "T1562.001",
        passed   = True,
        events   = sum(1 for e in log._events
                       if e.technique == "AMSI Bypass"),
        summary  = f"Method: {method}",
        elapsed  = elapsed,
    )
    log.add_result(r)
    return r
