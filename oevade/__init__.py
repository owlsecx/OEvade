# OEvade — EDR Evasion Technique Detection Tester
# Purple-team / detection-engineering tool. Simulates NON-DESTRUCTIVE
# indicators of common evasion techniques (AMSI bypass, ETW tampering,
# obfuscation, C2 beaconing, sleep masking, indirect syscalls, process
# injection, credential access, token manipulation — each mapped to
# MITRE ATT&CK) so blue teams can validate that their EDR/XDR
# behavioural rules fire. It does not perform the techniques: it emits
# their observable indicators, logs a run, scores detection coverage,
# and writes a MITRE detection-gap report. C2 host is forced to
# localhost / private unless an explicit override is given. Standard
# library only.

__version__ = "1.0"
__author__  = "khaled.s.haddad"
__website__ = "owlsec.org"
__license__ = "GPL-3.0"
