from __future__ import annotations

from datetime import datetime
from pathlib import Path
import csv

from .banner import banner
from .colour_design_system import _info, _ok, pause
from .constants import SITE, TOOL, VERSION
from .data_models import RunConfig, TechniqueResult
from .helpers import _section
from .run_log import RunLog
from .technique_registry import TECHNIQUES

# ═══════════════════════════════════════════════════════════════
# DETECTION GAP / MITRE COVERAGE REPORT  (defensive)
# ═══════════════════════════════════════════════════════════════


_DETECTION_CHECKS = [
    ("T1562.001", "AMSI Bypass",        "Alert on AmsiScanBuffer patch / encoded PS -enc"),
    ("T1562.006", "ETW Tampering",      "Alert on EtwEventWrite patch / provider GUID null"),
    ("T1027",     "Obfuscation",        "Alert on multi-layer encoding / IEX chains"),
    ("T1071",     "C2 Beaconing",       "Alert on jittered encrypted periodic outbound"),
    ("T1497.003", "Sleep Masking",      "Alert on non-standard Sleep / chunked waits"),
    ("T1055.004", "Indirect Syscalls",  "Alert on SSN walking / non-ntdll call stacks"),
    ("T1055",     "Process Injection",  "Alert on remote alloc/write/thread/APC"),
    ("T1003",     "Credential Access",  "Alert on LSASS handle / MiniDump / VSS / DCSync"),
    ("T1134",     "Token Manipulation", "Alert on DuplicateToken / PPID spoof / UAC COM"),
]


def write_detection_gap_report(log: "RunLog", cfg: "RunConfig",
                               operator_hits: dict | None = None) -> Path:
    """
    Produce a blue-team detection gap worksheet.
    operator_hits: optional {mitre_id: True/False} if operator marked detections.
    Default assumes UNKNOWN (needs operator review) — never claims false negatives.
    """
    cfg.output_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = cfg.output_dir / f"oevade_detection_gap_{ts}.csv"
    covered = {r.mitre_id.split("/")[0] for r in log._results}
    # also match compound ids
    for r in log._results:
        for part in r.mitre_id.replace(" ", "").split("/"):
            covered.add(part)

    rows = []
    for mitre, name, guidance in _DETECTION_CHECKS:
        simulated = any(mitre in c or c in mitre for c in covered) or name in {r.name for r in log._results}
        status = "UNKNOWN"
        if operator_hits and mitre in operator_hits:
            status = "DETECTED" if operator_hits[mitre] else "MISSED"
        elif not simulated:
            status = "NOT_SIMULATED"
        rows.append({
            "mitre_id": mitre,
            "technique": name,
            "simulated": "yes" if simulated else "no",
            "detection_status": status,
            "blue_team_guidance": guidance,
            "siem_hint": f"correlation rule for {mitre} — review EDR console timestamps",
        })

    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # Companion markdown advisory
    md = cfg.output_dir / f"oevade_detection_gap_{ts}.md"
    lines = [
        f"# OEvade Detection Gap Worksheet — {ts}",
        "",
        f"Tool: {TOOL} {VERSION} · {SITE}",
        "",
        "Fill detection_status after reviewing EDR/SIEM (DETECTED / MISSED).",
        "",
        "| MITRE | Technique | Simulated | Status | Guidance |",
        "|-------|-----------|-----------|--------|----------|",
    ]
    for r in rows:
        lines.append(
            f"| {r['mitre_id']} | {r['technique']} | {r['simulated']} | "
            f"{r['detection_status']} | {r['blue_team_guidance']} |"
        )
    lines += [
        "",
        "## Next steps",
        "1. Import CSV into purple-team tracker",
        "2. Map MISSED rows to new/tuned detection rules",
        "3. Re-run OEvade --dry-run then live-sim in lab only",
        "",
    ]
    md.write_text("\n".join(lines), encoding="utf-8")
    return path


def action_detection_gap(cfg: RunConfig) -> None:
    banner()
    _section("DETECTION GAP WORKSHEET")
    _info("Builds a MITRE coverage CSV/MD for blue-team review.")
    _info("Uses last headless/full-chain results if available; else template.")
    log = RunLog(cfg)
    # Mark all techniques as "would be simulated" for worksheet template
    for tech in TECHNIQUES:
        log.add_result(TechniqueResult(
            name=tech.name, mitre_id=tech.mitre_id, passed=True,
            events=0, summary="worksheet template", elapsed=0.0))
    path = write_detection_gap_report(log, cfg)
    _ok(f"Detection gap CSV → {path}")
    _ok(f"Markdown twin     → {path.with_suffix('.md')}")
    pause()
