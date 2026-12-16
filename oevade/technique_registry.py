from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from .data_models import RunConfig, TechniqueResult
from .run_log import RunLog
from .tech_amsi import sim_amsi_bypass
from .tech_c2_beacon import sim_c2_beacon
from .tech_credential_access import sim_credential_access
from .tech_etw import sim_etw_tamper
from .tech_obfuscation import sim_obfuscation
from .tech_process_injection import sim_process_injection
from .tech_sleep_masking import sim_sleep_masking
from .tech_syscalls import sim_syscalls
from .tech_token_manipulation import sim_token_manipulation

# ═══════════════════════════════════════════════════════════════
# TECHNIQUE REGISTRY
# ═══════════════════════════════════════════════════════════════


@dataclass
class Technique:
    key      : str
    name     : str
    mitre_id : str
    desc     : str
    fn       : Callable[[RunLog, RunConfig], TechniqueResult]
    needs_c2 : bool = False
    needs_dur: bool = False


TECHNIQUES: list[Technique] = [
    Technique("1", "AMSI Bypass",        "T1562.001",
              "Obfuscated PS patterns — AMSI symbol patching",
              sim_amsi_bypass),
    Technique("2", "ETW Tampering",      "T1562.006",
              "Trace event suppression — provider GUID nulling",
              sim_etw_tamper),
    Technique("3", "Obfuscation",        "T1027",
              "Multi-layer encoding pipeline",
              sim_obfuscation),
    Technique("4", "C2 Beaconing",       "T1071/T1573",
              "Encrypted jittered beacon with C2 profile",
              sim_c2_beacon, needs_c2=True),
    Technique("5", "Sleep Masking",      "T1497.003",
              "Chunked jittered delay — stack-encrypted dormancy",
              sim_sleep_masking, needs_dur=True),
    Technique("6", "Indirect Syscalls",  "T1055.004",
              "NT syscall SSN resolution — indirect stub invocation",
              sim_syscalls),
    Technique("7", "Process Injection",  "T1055",
              "Remote thread / APC / hollowing chain",
              sim_process_injection),
    Technique("8", "Credential Access",  "T1003",
              "LSASS dump / DCSync / SAM extraction simulation",
              sim_credential_access),
    Technique("9", "Token Manipulation", "T1134",
              "Token theft / impersonation / PPID spoofing",
              sim_token_manipulation),
]

TECH_MAP: dict[str, Technique] = {t.key: t for t in TECHNIQUES}
FULL_KEY = "A"
