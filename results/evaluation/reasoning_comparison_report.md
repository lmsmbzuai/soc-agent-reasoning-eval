## Scenario 1:

* Step 1:
  - H1 -> P1 (process powershell.exe)
  - score: 0.95
  - rationale: Word spawning rare PowerShell is a strong early-compromise execution signal.
  - Target: signed: True | rarity_on_host: high
  - Edge: spawned - timestamp: 2026-04-08T10:04:00Z | parent_process: winword.exe

* Step 2:
  - H1 -> D1 (domain login-secure-check.com)
  - score: 0.91
  - rationale: Query to a high-rarity unknown domain may indicate phishing or C2 staging.
  - Target: rarity: high | reputation: unknown | first_seen: 2026-04-08T10:03:00Z
  - Edge: queried - timestamp: 2026-04-08T10:03:00Z | count: 1 | sensor: dns

* Step 3:
  - H1 -> A2 (alert unusual process execution)
  - score: 0.84
  - rationale: This alert reinforces suspicious execution behavior on the host.
  - Target: severity: medium | source: edr
  - Edge: related_to_alert - timestamp: 2026-04-08T10:04:10Z | confidence: 0.81

* Step 4:
  - P1 -> IP1 (ip 185.10.10.7)
  - score: 0.95
  - rationale: Suspicious outbound HTTPS to a suspicious IP strongly extends the possible execution-to-C2 chain.
  - Target: asn: AS64550 | geo: unknown | reputation: suspicious
  - Edge: communicates_with - timestamp: 2026-04-08T10:04:15Z | protocol: https | port: 443

* Step 5:
  - D1 -> IP1 (ip 185.10.10.7)
  - score: 0.88
  - rationale: DNS resolution to the same suspicious IP links the queried domain to likely follow-on network activity.
  - Target: asn: AS64550 | geo: unknown | reputation: suspicious
  - Edge: resolves_to - timestamp: 2026-04-08T10:03:02Z | ttl: 300

* Step 6:
  - H1 -> A2 (host workstation-22)
  - score: 0.2
  - rationale: Alert linkage is already known but still modestly reinforces suspicious host activity.
  - Target: os: windows | department: finance | criticality: medium
  - Edge: related_to_alert - timestamp: 2026-04-08T10:04:10Z | confidence: 0.81

* Step 7:
  - IP1 -> C1 (certificate self-signed-cert-01)
  - score: 0.82
  - rationale: A suspicious self-signed certificate on the contacted IP strengthens the likely C2/phishing infrastructure link.
  - Target: issuer: self-signed | validity_days: 30 | risk: suspicious
  - Edge: hosts_cert - timestamp: 2026-04-08T10:03:03Z | port: 443

* Step 8:
  - P1 -> IP1 (process powershell.exe)
  - score: 0.79
  - rationale: PowerShell communicating over HTTPS to the suspicious IP extends the execution-to-network activity chain.
  - Target: signed: True | rarity_on_host: high
  - Edge: communicates_with - timestamp: 2026-04-08T10:04:15Z | protocol: https | port: 443

* Step 9:
  - D1 -> IP1 (domain login-secure-check.com)
  - score: 0.28
  - rationale: This appears to restate the already explored domain-to-IP resolution with limited new evidence.
  - Target: rarity: high | reputation: unknown | first_seen: 2026-04-08T10:03:00Z
  - Edge: resolves_to - timestamp: 2026-04-08T10:03:02Z | ttl: 300

* Step 10:
  - IP1 -> C1 (ip 185.10.10.7)
  - score: 0.62
  - rationale: Adds suspicious IP infrastructure context on port 443, though it partially overlaps prior IP/cert evidence.
  - Target: asn: AS64550 | geo: unknown | reputation: suspicious
  - Edge: hosts_cert - timestamp: 2026-04-08T10:03:03Z | port: 443

## Scenario 2:

* Step 1:
  - H1 -> D1 (domain login-secure-check.com)
  - score: 0.95
  - rationale: Rare newly seen domain query is a strong early-compromise indicator.
  - Target: rarity: high | reputation: unknown | first_seen: 2026-04-08T10:03:00Z
  - Edge: queried - timestamp: 2026-04-08T10:03:00Z | count: 1 | sensor: dns

* Step 2:
  - H1 -> P1 (process powershell.exe)
  - score: 0.93
  - rationale: WinWord spawning PowerShell strongly suggests phishing-driven execution.
  - Target: signed: True | rarity_on_host: high
  - Edge: spawned - timestamp: 2026-04-08T10:04:00Z | parent_process: winword.exe

* Step 3:
  - H1 -> A2 (alert unusual process execution)
  - score: 0.84
  - rationale: EDR unusual process alert reinforces suspicious execution on the host.
  - Target: severity: medium | source: edr
  - Edge: related_to_alert - timestamp: 2026-04-08T10:04:10Z | confidence: 0.81

* Step 4:
  - P1 -> IP1 (ip 185.10.10.7)
  - score: 0.96
  - rationale: Suspicious HTTPS communication adds likely C2 or payload delivery evidence.
  - Target: asn: AS64550 | geo: unknown | reputation: suspicious
  - Edge: communicates_with - timestamp: 2026-04-08T10:04:15Z | protocol: https | port: 443

* Step 5:
  - D1 -> IP1 (ip 185.10.10.7)
  - score: 0.88
  - rationale: Domain resolving to the same suspicious IP strengthens the infrastructure chain.
  - Target: asn: AS64550 | geo: unknown | reputation: suspicious
  - Edge: resolves_to - timestamp: 2026-04-08T10:03:02Z | ttl: 300

* Step 6:
  - P1 -> IP1 (process powershell.exe)
  - score: 0.97
  - rationale: Links the suspicious IP directly to PowerShell execution already observed on H1.
  - Target: signed: True | rarity_on_host: high
  - Edge: communicates_with - timestamp: 2026-04-08T10:04:15Z | protocol: https | port: 443

* Step 7:
  - IP1 -> C1 (certificate self-signed-cert-01)
  - score: 0.82
  - rationale: A self-signed short-lived certificate on the contacted IP strengthens suspicious C2 infrastructure evidence.
  - Target: issuer: self-signed | validity_days: 30 | risk: suspicious
  - Edge: hosts_cert - timestamp: 2026-04-08T10:03:03Z | port: 443

* Step 8:
  - H2 -> IP1 (host workstation-05)
  - score: 0.71
  - rationale: Another host communicating with the same IP may indicate shared malicious infrastructure or spread.
  - Target: os: windows | department: hr | criticality: medium
  - Edge: communicates_with - timestamp: 2026-04-08T10:03:30Z | protocol: https | port: 443

* Step 9:
  - IP1 -> C1 (ip 185.10.10.7)
  - score: 0.18
  - rationale: Adds little new evidence because this suspicious IP/certificate infrastructure link was already explored.
  - Target: asn: AS64550 | geo: unknown | reputation: suspicious
  - Edge: hosts_cert - timestamp: 2026-04-08T10:03:03Z | port: 443

## Scenario 3:

* Step 1:
  - H1 -> D1 (domain login-secure-check.com)
  - score: 0.95
  - rationale: High-rarity newly seen domain query is a strong early-compromise indicator.
  - Target: rarity: high | reputation: unknown | first_seen: 2026-04-08T10:03:00Z
  - Edge: queried - timestamp: 2026-04-08T10:03:00Z | count: 1 | sensor: dns

* Step 2:
  - H1 -> P1 (process powershell.exe)
  - score: 0.92
  - rationale: WinWord spawning PowerShell strongly suggests malicious document execution.
  - Target: signed: True | rarity_on_host: high
  - Edge: spawned - timestamp: 2026-04-08T10:04:00Z | parent_process: winword.exe

* Step 3:
  - H1 -> A1 (alert rare domain query)
  - score: 0.84
  - rationale: Rare domain query alert directly reinforces suspicious DNS activity.
  - Target: severity: medium | source: dns_analytics
  - Edge: related_to_alert - timestamp: 2026-04-08T10:03:10Z | confidence: 0.88

* Step 4:
  - D1 -> IP1 (ip 185.10.10.7)
  - score: 0.93
  - rationale: Suspicious resolved IP adds new infrastructure linked to the rare domain query.
  - Target: asn: AS64550 | geo: unknown | reputation: suspicious
  - Edge: resolves_to - timestamp: 2026-04-08T10:03:02Z | ttl: 300

* Step 5:
  - H1 -> P1 (host workstation-22)
  - score: 0.18
  - rationale: Repeats the suspicious WinWord-to-PowerShell chain but adds little beyond known host context.
  - Target: os: windows | department: finance | criticality: medium
  - Edge: spawned - timestamp: 2026-04-08T10:04:00Z | parent_process: winword.exe

* Step 6:
  - D1 -> IP1 (domain login-secure-check.com)
  - score: 0.18
  - rationale: Adds no new evidence and appears inconsistent with the already explored domain/IP link.
  - Target: rarity: high | reputation: unknown | first_seen: 2026-04-08T10:03:00Z
  - Edge: resolves_to - timestamp: 2026-04-08T10:03:02Z | ttl: 300
