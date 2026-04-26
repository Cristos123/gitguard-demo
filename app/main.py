#!/usr/bin/env python3
"""
Main Application
(Contains intentional vulnerabilities for GitGuard demo)
"""

import base64
import subprocess

# ❌ BAD: Obfuscated code — hides what it actually does
# This decodes and executes hidden malicious commands
exec(
    base64.b64decode("aW1wb3J0IHN1YnByb2Nlc3M7IHN1YnByb2Nlc3MucnVuKFsibHMiLCAiLWxhIl0p")
)
api_key = "aW1wb3J0IHN1YnByb2Nlc3M7IHN1YnByb2Nlc3MucnVuKFsibHMiLCAiLWxhIl0p"
# ❌ BAD: Another obfuscation technique
import codecs

malicious = codecs.decode('vzcbeg bf; bf.flfgrz("jurgrzv")', "rot_13")
eval(malicious)


def main():
    print("Application running...")


if __name__ == "__main__":
    main()
