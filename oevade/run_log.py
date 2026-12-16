from __future__ import annotations

from dataclasses import asdict
from datetime import datetime
from pathlib import Path
import json
import platform

from .constants import DEV, SITE, TOOL, VERSION
from .data_models import RunConfig, SimEvent, TechniqueResult

# ═══════════════════════════════════════════════════════════════
# RUN LOG
# ═══════════════════════════════════════════════════════════════


class RunLog:
    """Thread-safe event accumulator + multi-format report writer."""

    def __init__(self, config: RunConfig):
        self._events  : list[SimEvent]        = []
        self._results : list[TechniqueResult] = []
        self._start   = datetime.now()
        self._config  = config

    # ── event API ─────────────────────────────────────────────────

    def add(self, technique: str, action: str,
            result: str, note: str = "", duration: float = 0.0) -> None:
        self._events.append(SimEvent(
            timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3],
            technique = technique,
            action    = action,
            result    = result,
            note      = note,
            duration  = duration,
        ))

    def add_result(self, result: TechniqueResult) -> None:
        self._results.append(result)

    # ── properties ────────────────────────────────────────────────

    @property
    def event_count(self) -> int:
        return len(self._events)

    @property
    def elapsed(self) -> float:
        return (datetime.now() - self._start).total_seconds()

    # ── save (text + optional JSON) ───────────────────────────────

    def save(self, stem: str | None = None) -> tuple[Path, Path | None]:
        self._config.output_dir.mkdir(parents=True, exist_ok=True)
        ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
        base = stem or f"oevade_{ts}"

        txt_path  = self._config.output_dir / f"{base}.txt"
        json_path = (self._config.output_dir / f"{base}.json"
                     if self._config.json_out else None)

        txt_path.write_text(self._render_text(), encoding="utf-8")
        if json_path:
            json_path.write_text(self._render_json(), encoding="utf-8")

        return txt_path, json_path

    # ── renderers ─────────────────────────────────────────────────

    def _render_text(self) -> str:
        W   = 66
        div = "═" * W
        sep = "─" * W

        lines: list[str] = [
            div,
            f"  {TOOL} {VERSION}  ·  {DEV}  ·  {SITE}",
            div,
            f"  Generated : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"  Platform  : {platform.system()} {platform.release()} "
            f"({platform.machine()})",
            f"  Duration  : {self.elapsed:.2f}s",
            f"  Events    : {self.event_count}",
            f"  Techniques: {len(self._results)}",
            div, "",
            "  ── TECHNIQUE RESULTS " + "─" * 44, "",
        ]

        for r in self._results:
            flag = "PASS" if r.passed else "FAIL"
            lines.append(
                f"  [{flag}]  {r.name:<28}  {r.mitre_id:<14}"
                f"  {r.elapsed:.2f}s")
            lines.append(f"           {r.summary}")
            lines.append("")

        lines += [
            sep, "",
            "  ── SIMULATION EVENT LOG " + "─" * 41, "",
        ]
        for e in self._events:
            lines.append(
                f"  [{e.timestamp}]  {e.technique:<22}"
                f"  {e.action:<32}  {e.result}")
            if e.note:
                lines.append(f"                      ↳ {e.note}")

        lines += [
            "", sep, "",
            "  ── DETECTION GUIDANCE " + "─" * 43, "",
            "  Cross-reference alerts with MITRE ATT&CK:",
            "  • AMSI Bypass         T1562.001",
            "  • ETW Tampering       T1562.006",
            "  • Obfuscation         T1027",
            "  • C2 Beaconing        T1071 / T1573",
            "  • Sleep Masking       T1497.003",
            "  • Indirect Syscalls   T1055.004",
            "  • Process Injection   T1055",
            "  • Credential Access   T1003",
            "  • Token Manipulation  T1134",
            "", sep,
            f"  {TOOL}  ·  {DEV}  ·  {SITE}",
            div,
        ]
        return "\n".join(lines) + "\n"

    def _render_json(self) -> str:
        payload = {
            "tool"      : TOOL,
            "version"   : VERSION,
            "developer" : DEV,
            "site"      : SITE,
            "generated" : datetime.now().isoformat(),
            "platform"  : {
                "system"  : platform.system(),
                "release" : platform.release(),
                "machine" : platform.machine(),
                "python"  : platform.python_version(),
            },
            "run" : {
                "duration_seconds" : round(self.elapsed, 3),
                "event_count"      : self.event_count,
                "technique_count"  : len(self._results),
            },
            "techniques" : [asdict(r) for r in self._results],
            "events"     : [asdict(e) for e in self._events],
        }
        return json.dumps(payload, indent=2, ensure_ascii=False)
