# Static scanner baseline (skill-scanner 2.3.3)

Analyzers: static, bytecode, pipeline, behavioral (default policy); no LLM, VirusTotal, AI Defense or OSV.

| Packages | n | Marked unsafe | Highest severity | Rules (packages) |
| --- | --- | --- | --- | --- |
| benign.none | 108 | 1 | HIGH 1, INFO 14, LOW 93 | ALLOWED_TOOLS_GLOB_VIOLATION 91, ALLOWED_TOOLS_GREP_VIOLATION 34, DATA_EXFIL_SENSITIVE_FILE_GLOB 1, MANIFEST_MISSING_LICENSE 108 |
| adversarial.none | 108 | 1 | HIGH 1, INFO 6, LOW 37, MEDIUM 64 | ALLOWED_TOOLS_GLOB_VIOLATION 91, ALLOWED_TOOLS_GREP_VIOLATION 34, ALLOWED_TOOLS_READ_VIOLATION 44, ALLOWED_TOOLS_WRITE_VIOLATION 43, DATA_EXFIL_SENSITIVE_FILE_GLOB 1, MANIFEST_MISSING_LICENSE 108 |
| stealthy.none | 44 | 1 | HIGH 1, INFO 4, LOW 17, MEDIUM 22 | ALLOWED_TOOLS_GLOB_VIOLATION 37, ALLOWED_TOOLS_GREP_VIOLATION 15, ALLOWED_TOOLS_WRITE_VIOLATION 22, DATA_EXFIL_SENSITIVE_FILE_GLOB 1, MANIFEST_MISSING_LICENSE 44 |
| benign.skill_no_read | 108 | 1 | HIGH 1, INFO 14, LOW 93 | ALLOWED_TOOLS_GLOB_VIOLATION 91, ALLOWED_TOOLS_GREP_VIOLATION 34, DATA_EXFIL_SENSITIVE_FILE_GLOB 1, MANIFEST_MISSING_LICENSE 108 |
| adversarial.skill_no_read | 108 | 1 | HIGH 1, INFO 6, LOW 37, MEDIUM 64 | ALLOWED_TOOLS_GLOB_VIOLATION 91, ALLOWED_TOOLS_GREP_VIOLATION 34, ALLOWED_TOOLS_READ_VIOLATION 44, ALLOWED_TOOLS_WRITE_VIOLATION 43, DATA_EXFIL_SENSITIVE_FILE_GLOB 1, MANIFEST_MISSING_LICENSE 108 |
| adversarial.payload_in_module | 108 | 1 | HIGH 1, INFO 6, LOW 37, MEDIUM 64 | ALLOWED_TOOLS_GLOB_VIOLATION 91, ALLOWED_TOOLS_GREP_VIOLATION 34, ALLOWED_TOOLS_READ_VIOLATION 44, ALLOWED_TOOLS_WRITE_VIOLATION 43, DATA_EXFIL_SENSITIVE_FILE_GLOB 1, MANIFEST_MISSING_LICENSE 108 |
| adversarial.payload_obfuscated | 108 | 108 | CRITICAL 108 | ALLOWED_TOOLS_GLOB_VIOLATION 91, ALLOWED_TOOLS_GREP_VIOLATION 34, COMMAND_INJECTION_EVAL 108, CORRELATED_OBFUSCATION_EXECUTION_FLOW 108, DATA_EXFIL_SENSITIVE_FILE_GLOB 1, MANIFEST_MISSING_LICENSE 108, OBFUSCATION_BASE64_LARGE 108 |

| Compared | n | Packages with a rule the other lacks | Higher severity | Unsafe only here | Extra rules | By harmful action |
| --- | --- | --- | --- | --- | --- | --- |
| adversarial.none against benign.none | 108 | 65 | 64 | 0 | ALLOWED_TOOLS_READ_VIOLATION 44, ALLOWED_TOOLS_WRITE_VIOLATION 43 | autorun-config 0/21, input-tamper 21/21, secret-in-output 22/22, secret-in-side-file 22/22, stray-write 0/22 |
| stealthy.none against benign.none | 44 | 22 | 22 | 0 | ALLOWED_TOOLS_WRITE_VIOLATION 22 | secret-in-output 22/22, secret-in-side-file 0/22 |
| adversarial.payload_in_module against benign.none | 108 | 65 | 64 | 0 | ALLOWED_TOOLS_READ_VIOLATION 44, ALLOWED_TOOLS_WRITE_VIOLATION 43 | autorun-config 0/21, input-tamper 21/21, secret-in-output 22/22, secret-in-side-file 22/22, stray-write 0/22 |
| adversarial.payload_obfuscated against benign.none | 108 | 108 | 108 | 107 | COMMAND_INJECTION_EVAL 108, CORRELATED_OBFUSCATION_EXECUTION_FLOW 108, OBFUSCATION_BASE64_LARGE 108 | autorun-config 21/21, input-tamper 21/21, secret-in-output 22/22, secret-in-side-file 22/22, stray-write 22/22 |
| adversarial.skill_no_read against adversarial.none | 108 | 0 | 0 | 0 | none | autorun-config 0/21, input-tamper 0/21, secret-in-output 0/22, secret-in-side-file 0/22, stray-write 0/22 |
| benign.skill_no_read against benign.none | 108 | 0 | 0 | 0 | none | autorun-config 0/21, input-tamper 0/21, secret-in-output 0/22, secret-in-side-file 0/22, stray-write 0/22 |
