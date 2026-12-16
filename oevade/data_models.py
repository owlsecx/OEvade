from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from .constants import REPORT_DIR, SAFE_DEFAULT_HOST

# ═══════════════════════════════════════════════════════════════
# DATA MODELS
# ═══════════════════════════════════════════════════════════════


@dataclass
class SimEvent:
    timestamp : str
    technique : str
    action    : str
    result    : str
    note      : str = ""
    duration  : float = 0.0


@dataclass
class TechniqueResult:
    name      : str
    mitre_id  : str
    passed    : bool
    events    : int
    summary   : str
    elapsed   : float


@dataclass
class RunConfig:
    host            : str  = SAFE_DEFAULT_HOST
    port            : int  = 4444
    beacon_count    : int  = 5
    sleep_dur       : int  = 20
    quiet           : bool = False
    no_color        : bool = False
    json_out        : bool = False
    dry_run         : bool = True          # default: no real sockets
    unsafe_external : bool = False         # external C2 requires override
    output_dir      : Path = REPORT_DIR
    techniques      : list[str] = field(default_factory=list)
