from __future__ import annotations

import random
import time

from .colour_design_system import _det, _info, _ok, _sim, color
from .data_models import RunConfig, TechniqueResult
from .helpers import _section
from .run_log import RunLog
from . import colour_design_system as cds

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE 6 — INDIRECT SYSCALLS  [T1055.004]
# ═══════════════════════════════════════════════════════════════


_SYSCALLS: list[tuple[str, str, str]] = [
    ("NtAllocateVirtualMemory", "0x0018", "Allocate RWX memory region"),
    ("NtProtectVirtualMemory",  "0x0050", "Flip page protection bits"),
    ("NtWriteVirtualMemory",    "0x003A", "Write shellcode to remote PID"),
    ("NtCreateThreadEx",        "0x00C1", "Spawn remote thread in target"),
    ("NtQueueApcThread",        "0x0044", "Queue APC for alertable thread"),
    ("NtUnmapViewOfSection",    "0x002A", "Hollow target PE section"),
    ("NtOpenProcess",           "0x0026", "Open handle to target PID"),
    ("NtDuplicateToken",        "0x0042", "Duplicate impersonation token"),
]

_SYSCALL_RESOLVERS = [
    ("Hell's Gate",    "Dynamic SSN via ntdll EAT walk"),
    ("Halo's Gate",    "Patched ntdll fallback — neighbour scan"),
    ("Tartarus Gate",  "ETW-patched ntdll bypass via hooked stubs"),
    ("SysWhispers3",   "Compile-time embedded ASM stubs (random syscall)"),
    ("FreshyCalls",    "Sorted EAT walk — call-order SSN derivation"),
    ("RecycledGate",   "Use existing ret-gadgets as syscall proxies"),
]

def sim_syscalls(log: RunLog, cfg: RunConfig) -> TechniqueResult:
    _section("INDIRECT SYSCALLS  [T1055.004]")
    t0 = time.monotonic()

    resolver, detail = random.choice(_SYSCALL_RESOLVERS)
    _info(f"Resolver  : {color(resolver, cds.C.ORANGE)}")
    _info(f"Detail    : {color(detail, cds.C.DIM)}")
    _info(f"Simulating {len(_SYSCALLS)}-function NT syscall chain …")
    print()

    for fn, ssn, desc in _SYSCALLS:
        time.sleep(random.uniform(0.25, 0.65))
        _sim(f"Resolve  {color(fn, cds.C.WHITE):34s} SSN={color(ssn, cds.C.CYAN)}")
        time.sleep(random.uniform(0.12, 0.28))
        _sim(f"  → Invoke via indirect stub  {color('← ' + desc, cds.C.DIM)}")
        log.add("Syscall Evasion", f"{fn} ({ssn})", "SIMULATED", desc)
        print()

    _ok(f"Indirect syscall chain complete  ({resolver})")
    _det("EDR should flag: SSN walking · ntdll stomping · "
         "non-ntdll call stacks · unusual kernel transitions")

    elapsed = round(time.monotonic() - t0, 3)
    r = TechniqueResult(
        name     = "Indirect Syscalls",
        mitre_id = "T1055.004",
        passed   = True,
        events   = len(_SYSCALLS),
        summary  = f"Resolver={resolver}  functions={len(_SYSCALLS)}",
        elapsed  = elapsed,
    )
    log.add_result(r)
    return r
