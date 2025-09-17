# ShellGen

ShellGen is a modular reverse shell generator designed for penetration testers, red teamers, and automation enthusiasts. It supports multiple languages, encoding methods, and obfuscation techniques to produce flexible and evasive payloads.

---

## Features
```
-One-liner reverse shells for Bash, Python, PowerShell, Netcat, PHP, Ruby, and Perl
-Multiple encoding options: Base64, Hex, URL, ROT13, Gzip
-Language-specific obfuscation for Bash, Python, and PowerShell
-Modular architecture for easy extension and testing
-Clean output formatting for copy-paste or integration
```
---

## Extending ShellGen

Want to add a new language or encoding method? Just:

- Add a new function to 
`generators.py` or `encoder.py`
- Register it in the corresponding dictionary
- Optionally add obfuscation logic in `obfuscate.py`

ShellGen is designed to be modular and easy to extend.

---

⚠️Disclaimer

This tool is intended for educational and authorized security testing purposes only.
Use responsibly and only on systems you own or have explicit permission to test.

---