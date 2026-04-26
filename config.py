# Application Configuration
# WARNING: This file contains sensitive credentials
# (This is intentional for GitGuard demo purposes)

import os

# ❌ BAD: Hardcoded AWS credentials directly in source code
# Anyone who sees this repo can steal your AWS account
# AWS_ACCESS_KEY_ID     = "AKIAIOSFODNN7EXAMPLE"
# AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
AWS_REGION = "us-east-1"

# # ❌ BAD: Hardcoded database password
# DATABASE_URL = "postgresql://admin:SuperSecret123!@db.example.com:5432/production"
# DB_PASSWORD  = "SuperSecret123!"

# # ❌ BAD: Hardcoded API keys
# STRIPE_SECRET_KEY    = "sk_live_51MtwBwLkdIwHu7ix0AHtQwX6NWg8Fq7QKq5YGFy7WGB"
# OPENAI_API_KEY       = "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"
# GITHUB_TOKEN         = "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"
# SENDGRID_API_KEY     = "SG.xxxxxxxxxxxxxxxxxxxxxx.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
# SLACK_BOT_TOKEN      = "xoxb-65677559833-9613778673399-abcdefghijklmnop"
# ❌ BAD PATTERN: Hardcoded AWS credentials (FAKE - for demo only)
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"  # fake
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/EXAMPLE"  # fake

# ❌ BAD PATTERN: Hardcoded API keys (FAKE - for demo only)
STRIPE_SECRET_KEY = "sk_live_FAKEFAKEFAKEFAKE1234567890"
OPENAI_API_KEY = "sk-FAKEFAKEFAKEFAKEFAKEFAKEFAKEFAKE"
GITHUB_TOKEN = "ghp_FAKEFAKEFAKEFAKEFAKEFAKEFAKE123"
SLACK_BOT_TOKEN = "xoxb-FAKE-FAKE-FAKE-FAKE"
# ✅ GOOD: How it should be done — read from environment
# API_KEY = os.environ.get("API_KEY")
