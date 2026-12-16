from __future__ import annotations

import random
import time

from .colour_design_system import _det, _info, _sim, _warn, color
from .data_models import RunConfig, TechniqueResult
from .helpers import _section
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE 7 — PROCESS INJECTION  [T1055]
# ═══════════════════════════════════════════════════════════════


_INJECTION_TECHNIQUES: list[tuple[str, list[str]]] = [
    ("Classic DLL Injection", [
        "OpenProcess (PROCESS_ALL_ACCESS)",
        "VirtualAllocEx → RWX region",
        "WriteProcessMemory → DLL path",
        "CreateRemoteThread → LoadLibraryA",
    ]),
    ("Process Hollowing", [
        "CreateProcess (SUSPENDED)",
        "NtUnmapViewOfSection → hollow PE",
        "VirtualAllocEx → new image base",
        "WriteProcessMemory → injected PE",
        "SetThreadContext → new entry point",
        "ResumeThread",
    ]),
    ("APC Injection", [
        "OpenProcess → target PID",
        "VirtualAllocEx → RWX shellcode region",
        "WriteProcessMemory → shellcode",
        "OpenThread → alertable thread",
        "QueueUserAPC → shellcode ptr",
        "NtAlertResumeThread",
    ]),
    ("Thread Hijacking", [
        "OpenProcess + OpenThread",
        "SuspendThread",
        "GetThreadContext → save RIP",
        "VirtualAllocEx + WriteProcessMemory",
        "SetThreadContext → hijacked RIP",
        "ResumeThread",
    ]),
    ("Phantom DLL Hollowing", [
        "Map clean PE into memory (no disk write)",
        "Overwrite PE sections with shellcode",
        "Fix relocations + IAT",
        "Create thread at hollowed EP",
    ]),
    ("Early Bird APC", [
        "CreateProcess (SUSPENDED) — before AV hooks load",
        "VirtualAllocEx → RWX region in child",
        "WriteProcessMemory → shellcode",
        "QueueUserAPC on primary thread",
        "ResumeThread → APC fires before TLS callbacks",
    ]),
    ("Module Stomping", [
        "LoadLibraryEx (target benign DLL)",
        "Locate DLL .text section in remote PID",
        "WriteProcessMemory → overwrite .text",
        "CreateRemoteThread at stomped EP",
    ]),
]

def sim_process_injection(log: RunLog, cfg: RunConfig) -> TechniqueResult:
    _section("PROCESS INJECTION  [T1055]")
    t0 = time.monotonic()

    technique, steps = random.choice(_INJECTION_TECHNIQUES)
    fake_pid         = random.randint(1000, 9999)

    _info(f"Technique  : {color(technique, cds.C.ORANGE)}")
    _info(f"Target PID : {color(str(fake_pid), cds.C.WHITE)}  "
          f"{color('(simulated — NOT a real process)', cds.C.DIM)}")
    print()

    for i, step in enumerate(steps, 1):
        time.sleep(random.uniform(0.25, 0.65))
        _sim(f"Step {i:02}/{len(steps)}  {color(step, cds.C.WHITE)}")
        log.add("Process Injection", f"Step {i}: {step}",
                "SIMULATED", technique)

    print()
    _warn(f"PID {fake_pid} is synthetic — NO real process was accessed")
    _det("EDR should flag: remote memory alloc · cross-process writes · "
         "remote thread creation · APC injection patterns")

    elapsed = round(time.monotonic() - t0, 3)
    r = TechniqueResult(
        name     = "Process Injection",
        mitre_id = "T1055",
        passed   = True,
        events   = len(steps),
        summary  = f"Technique={technique}  steps={len(steps)}  "
                   f"fake_pid={fake_pid}",
        elapsed  = elapsed,
    )
    log.add_result(r)
    return r
