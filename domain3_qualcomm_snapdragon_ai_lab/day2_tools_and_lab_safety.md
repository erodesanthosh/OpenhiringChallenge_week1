# Day 2: Approved Tools & Digital / Lab Safety Review

**Challenge:** Challenge 81 – Qualcomm Snapdragon AI Lab Build & Present Challenge 2026

## 1. Approved Tools Verified

| Tool / Runtime | Purpose | Approval / Safety Status |
| :--- | :--- | :--- |
| **Python 3.13.14** | Scripting, hardware/OS diagnostics, edge-AI prototyping | Official PSF runtime installed |
| **ONNX Runtime (`onnxruntime 1.30.0`)** | Local portable model inference runtime | Official PyPI package verified |
| **Git 2.53.0** | Version control & reproducible project logging | Official Git for Windows installed |
| **PowerShell 5.1 / Windows Terminal** | Command-line navigation & automation checks | Built-in OS shell |
| **Google Chrome / VS Code / Antigravity IDE** | Documentation, code editing, and portal submission | Approved workspace tools |

## 2. Lab & Digital Safety Rules Checklist

- [x] **No Secrets in Code or Repo:** Verified `.gitignore` excludes temporary logs/caches and no passwords, tokens, or private keys exist in any file.
- [x] **Least-Privilege Execution:** All scripts operate strictly inside the project workspace (`d:\ALL\BIT\CODE\openhiring\week1`) without modifying system directories or registry settings.
- [x] **Input & Path Validation:** File navigation labs resolve paths against an isolated sandbox directory so cleanup cannot touch unrelated workspace files.
- [x] **Hardware & Workspace Hygiene:** Verified disk free space, memory headroom, and clean shutdown of background processes after testing.
- [x] **Authentic Evidence Standard:** All baseline measurements, logs, and screenshots are generated directly from real local executions.
