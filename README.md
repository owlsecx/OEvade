<h1 align="center">🦉 OEvade</h1>

<p align="center"><b>EDR Evasion Technique Detection Tester</b><br/>
purple team · detection engineering · non-destructive MITRE ATT&amp;CK indicators · coverage scoring</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Category-OAttack-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Version-1.0-0a0a0a?style=flat-square&labelColor=b30000"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OEvade/releases/tag/v1.0"><b>⬇️ Download v1.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED PURPLE-TEAM USE ONLY.** Run only in environments you own or
> have written permission to test. OEvade is **non-destructive**: it emits the
> *observable indicators* of evasion techniques to exercise your detections — it
> does not perform the techniques. The C2 host is forced to localhost / private
> unless you explicitly override it.

## 📌 Overview

> 🔓 Fully open source (GNU GPL-3.0) · pure Python standard library · no runtime dependencies.

OEvade is a **detection-engineering** tool: it simulates non-destructive
indicators of nine common evasion techniques — each mapped to **MITRE ATT&CK** —
so a blue team can confirm that its EDR/XDR behavioural rules actually fire. It
logs each run, scores detection coverage, and writes a MITRE **detection-gap
report**. It is deliberately *not* an attack tool: it produces the telemetry and
artefacts a technique would leave behind, not the technique itself.

Distinct from OCymulate (C2 beacon BAS) and OChain (host propagation discovery).

## 💭 Why I built this

"Our EDR will catch that" is a hypothesis, not a fact. Validating it usually
means running something genuinely dangerous in a lab, or trusting a vendor's
word. I wanted a safe, dependency-free way to fire the *indicators* of the
classic evasion techniques — AMSI, ETW, obfuscation, beaconing, sleep masking,
syscalls, injection, cred access, token games — mapped to ATT&CK, so a blue team
can see exactly which ones their rules detect and which slip through, and get a
gap report to act on. Hard safety rails keep it from ever becoming the real thing.

## ✨ Techniques (non-destructive indicators)

| # | Technique | ATT&CK |
|---|-----------|--------|
| 1 | AMSI bypass | T1562.001 |
| 2 | ETW tampering | T1562.006 |
| 3 | Obfuscation | T1027 |
| 4 | C2 beaconing | T1071 / T1573 |
| 5 | Sleep masking | T1497.003 |
| 6 | Indirect syscalls | T1055.004 |
| 7 | Process injection | T1055 |
| 8 | Credential access | T1003 |
| 9 | Token manipulation | T1134 |

## ✨ Features

- **Non-destructive** indicator simulation — nothing is actually executed
- **MITRE ATT&CK** mapping per technique, coverage scoring, **gap report**
- **Safety rails** — C2 host forced to localhost/private; `--unsafe-external` required for lab peers
- Run log, JSON output, `--dry-run`, `--live-sim`, `--quiet`, `--no-color`
- Interactive menu TUI and a full non-interactive CLI

## 📥 Install

```bash
git clone https://github.com/owlsecx/OEvade.git
cd OEvade
pip install .          # installs the `OEvade` command
# or: python3 -m oevade
```

## 🚀 Usage

```bash
OEvade                                   # interactive menu
OEvade --list                            # list techniques
OEvade --run amsi --dry-run              # simulate one technique (indicators only)
OEvade --run c2 --host 127.0.0.1 --count 10
OEvade --gap-report --json               # MITRE detection-gap report as JSON
```

## 🗂️ Project layout

A Python package (`oevade/`): `constants`, `colour_design_system`, `data_models`,
`run_log`, `helpers`, `banner`, the nine technique modules (`tech_amsi`,
`tech_etw`, `tech_obfuscation`, `tech_c2_beacon`, `tech_sleep_masking`,
`tech_syscalls`, `tech_process_injection`, `tech_credential_access`,
`tech_token_manipulation`), `detection_gap`, `summary`, `offer_save`,
`technique_registry`, `parameter_prompts`, `action_wrapper`, `help_screen`,
`main_menu`, `cli`, `signal_handler` and `entry_point`.

## 📦 Part of OwlSec Toolkit

275+ original security and privacy tools — [owlsec.org](https://owlsec.org).

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC — [GNU GPL-3.0](LICENSE).
