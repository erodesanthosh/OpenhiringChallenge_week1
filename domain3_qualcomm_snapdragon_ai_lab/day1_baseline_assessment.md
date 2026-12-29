# Day 1: Baseline Assessment — Computing & Digital Safety

**Challenge:** Challenge 81 – Qualcomm Snapdragon AI Lab Build & Present Challenge 2026 (Domain 3 – Emerging Technologies)  
**Focus:** Computing architecture fundamentals, OS/file hygiene, and digital/lab safety readiness.

## 1. Self-Assessment Matrix

| Competency Area | Topics Assessed | Baseline Rating (1–5) | Notes & Observations |
| :--- | :--- | :---: | :--- |
| **Computing Fundamentals** | CPU vs. GPU vs. NPU roles, RAM vs. storage hierarchy, 64-bit architectures | 4 / 5 | Reviewed heterogeneous compute concepts relevant to on-device AI inference. |
| **Operating Systems & Files** | Windows NT / POSIX paths, permissions, process monitoring, file metadata | 4 / 5 | Verified live system metrics programmatically via `day3_hardware_os_file_basics.py`. |
| **Command Line Navigation** | Directory listing, path resolution, recursive search, hashing (`SHA-256`) | 4 / 5 | Practised PowerShell navigation (`Get-ChildItem`, `Resolve-Path`, `Get-FileHash`) and Python `pathlib`. |
| **Digital & Cyber Safety** | Credential hygiene, `.gitignore`, least-privilege execution, no untrusted binaries | 4.5 / 5 | Confirmed no secrets/tokens committed to Git; verified HTTPS remote and local sandbox safety. |
| **Documentation & Logging** | Structured project logs, reproducible command logs, evidence capture | 4 / 5 | Established `project_log.md` with timestamps and verified test metrics. |

## 2. Computing & Digital Safety Diagnostic Questions (Completed)

1. **Why Never Commit Credentials or API Keys to Git?**  
   *Answer:* Git history persists across commits and public clones; leaked tokens can be scraped automatically within seconds. Always use environment variables and `.gitignore`.
2. **CPU vs. NPU for Edge AI Inference:**  
   *Answer:* CPUs handle general control logic well, while NPUs (like Hexagon NPU on Snapdragon) accelerate quantized matrix/tensor operations at much lower power per inference.
3. **Absolute vs. Relative Paths in Automation:**  
   *Answer:* Relative paths depend on the current working directory (`cwd`), whereas resolving paths via `Path(__file__).resolve()` ensures scripts behave deterministically regardless of invocation directory.

## 3. Baseline Summary

- **Overall Readiness:** **20.5 / 25 (82%) — Ready for Emerging Tech & Edge-AI Lab Progression**
