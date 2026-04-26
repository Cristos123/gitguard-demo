#!/usr/bin/env bash
# Deployment Script
# (Contains intentional vulnerabilities for GitGuard demo)

# ❌ BAD: Opens permissions too wide — anything can read/write/execute
sudo chmod 777 /var/www/html

# ❌ BAD: Gives current user root ownership of system directory
sudo chown root /etc/passwd

# ❌ BAD: Adds current user to sudoers without password requirement
echo "$USER ALL=(ALL) NOPASSWD: ALL" | sudo tee -a /etc/sudoers

# ❌ BAD: Destroys entire filesystem (NEVER run this)
# rm -rf /

echo "Deployed!"
