from __future__ import annotations

from typing import Callable
import base64
import random
import time

from .colour_design_system import _det, _info, _sim, _warn, color
from .data_models import RunConfig, TechniqueResult
from .helpers import _rand_str, _section
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE 3 — OBFUSCATION  [T1027]
# ═══════════════════════════════════════════════════════════════


_OBF_PIPELINE: list[tuple[str, str, Callable[[bytes], bytes]]] = [
    ("Char substitution",
     "Replace chars with Unicode homoglyphs",
     lambda b: b.replace(b"a", b"\xc3\xa0")),
    ("String splitting",
     "Fragment to defeat static YARA rules",
     lambda b: b64enc(b)),
    ("XOR encoding",
     "Single-byte XOR with rotating key",
     lambda b: _xor(b, random.randint(1, 255))),
    ("Base64 layer",
     "Standard base64 encode",
     lambda b: base64.b64encode(b)),
    ("Reverse + base64",
     "Reverse bytes then base64",
     lambda b: base64.b64encode(b[::-1])),
    ("Null-byte padding",
     "Interleave null bytes — confuse static parsers",
     lambda b: b64enc(bytes(x for pair in zip(b, b"\x00" * len(b))
                            for x in pair))),
    ("Invoke-Expression chain",
     "IEX alias simulation: &(gcm i*x)",
     lambda b: base64.b64encode(b"IEX(" + b + b")")),
]

def b64enc(data: bytes) -> bytes:
    return base64.b64encode(data)

def _xor(data: bytes, key: int) -> bytes:
    return bytes(b ^ key for b in data)


def sim_obfuscation(log: RunLog, cfg: RunConfig) -> TechniqueResult:
    _section("COMMAND OBFUSCATION  [T1027]")
    t0 = time.monotonic()

    _info("Simulating multi-layer obfuscation pipeline …")
    print()

    n_layers = random.randint(3, len(_OBF_PIPELINE))
    chosen   = random.sample(_OBF_PIPELINE, n_layers)
    _info(f"Pipeline depth : {color(str(n_layers), cds.C.WHITE)} layers")
    print()

    payload: bytes = b"OEvade-obf-test-" + _rand_str(8).encode()

    for i, (name, desc, fn) in enumerate(chosen, 1):
        time.sleep(random.uniform(0.18, 0.45))
        try:
            payload = fn(payload)
        except Exception:
            payload = base64.b64encode(payload)
        preview = payload[:52].decode("latin-1", errors="replace")
        _sim(f"Layer {i:02}/{n_layers:02}  "
             f"{color(name, cds.C.WHITE):28s}  "
             f"{color('← ' + desc, cds.C.DIM)}")
        _sim(f"         → {color(preview + '…', cds.C.DIM)}")
        log.add("Obfuscation", f"Layer {i}: {name}", "SIMULATED", desc)

    print()
    _warn("Pipeline output is a safe test string — NOT executed")
    _det("EDR should flag: multi-layer encoding · IEX chains · "
         "char substitution · YARA evasion patterns")

    elapsed = round(time.monotonic() - t0, 3)
    r = TechniqueResult(
        name     = "Obfuscation",
        mitre_id = "T1027",
        passed   = True,
        events   = n_layers,
        summary  = f"{n_layers}-layer pipeline: "
                   f"{' → '.join(name for name, _, _ in chosen)}",
        elapsed  = elapsed,
    )
    log.add_result(r)
    return r
