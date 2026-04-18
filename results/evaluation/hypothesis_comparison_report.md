# Hypothesis Comparison Report

_Generated: 2026-04-15 07:25 UTC_

**Analyst Query:** Determine whether the workstation-22 (H1) is involved in early-stage compromise or malicious activity.

---

## Assessment
- **Scenario 1:** malicious_likely
- **Scenario 2:** malicious_likely
- **Scenario 3:** suspicious

## Type
- **Scenario 1:** document-triggered PowerShell with possible C2 staging
- **Scenario 2:** phishing-driven PowerShell with suspicious external C2
- **Scenario 3:** possible malicious document execution with suspicious DNS lookup

## Confidence
- **Scenario 1:** 0.89
- **Scenario 2:** 0.90
- **Scenario 3:** 0.84

## Evidence
- **Scenario 1:**
    - winword.exe spawned powershell.exe
    - high-rarity powershell.exe on host
    - host queried high-rarity domain login-secure-check.com
    - domain login-secure-check.com resolved to suspicious IP 185.10.10.7
    - powershell.exe communicated with 185.10.10.7 over https:443
    - 185.10.10.7 hosted suspicious self-signed certificate on 443
    - edr alert unusual process execution
- **Scenario 2:**
    - high-rarity domain query
    - winword.exe spawned powershell.exe
    - edr unusual process execution alert
    - powershell.exe https communication to suspicious ip
    - domain resolves to suspicious ip
    - self-signed 30-day certificate on contacted ip
    - second host also communicates with same ip
- **Scenario 3:**
    - host queried high-rarity domain login-secure-check.com
    - rare domain query alert from dns_analytics
    - domain resolved to suspicious IP 185.10.10.7
    - winword.exe spawned powershell.exe
    - powershell.exe high rarity on host

## Key Nodes
- **Scenario 1:** H1, P1, D1, IP1, C1, A2
- **Scenario 2:** H1, D1, P1, IP1, C1, A2, H2
- **Scenario 3:** H1, D1, A1, IP1, P1

## Rationale
- **Scenario 1:** The sequence of Word spawning rare PowerShell followed by DNS lookup and HTTPS communication to suspicious infrastructure is consistent with early-stage compromise activity.
- **Scenario 2:** The sequence of rare domain lookup, WinWord-launched PowerShell, and HTTPS traffic to suspicious infrastructure is consistent with early-stage compromise on H1.
- **Scenario 3:** The combination of a rare domain lookup to suspicious infrastructure and WinWord spawning a rare PowerShell process is consistent with possible early-stage compromise.

## Next Investigation Steps
- **Scenario 1:**
    - Retrieve Word document lineage and command-line for powershell.exe on H1
    - Collect full network telemetry and any downloaded content for 185.10.10.7 and login-secure-check.com
    - Isolate H1 and scan for persistence or additional child processes spawned after powershell.exe
- **Scenario 2:**
    - Collect the full PowerShell command line and WinWord parent document details on H1
    - Isolate and triage H1, then review any related activity on H2 to the same IP
    - Block or further detonate login-secure-check.com and 185.10.10.7, and inspect TLS/session telemetry
- **Scenario 3:**
    - Retrieve PowerShell command-line and script block logs for P1
    - Examine the originating Word document and user activity around 2026-04-08T10:04:00Z
    - Check for additional connections or follow-on process activity involving 185.10.10.7 and login-secure-check.com
