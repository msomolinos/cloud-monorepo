# Quick Start Guide

## TL;DR - Get Started in 3 Commands

```bash
# 1. Set your GCP project
export GCP_PROJECT_ID=your-gcp-project

# 2. Run complete initialization (one-time setup)
task init

# 3. Deploy your infrastructure
task pulumi:up
```

---

## Understanding the Setup

### Do you need to create the bucket and KMS first?

**Short answer: Yes, but it's automatic.**

The `task bootstrap` command (included in `task init`) automatically creates:
- ✅ GCS bucket for Pulumi state: `{your-project}-pulumi-state`
- ✅ KMS keyring and key for secret encryption
- ✅ Enables necessary GCP APIs

**You only need to run it ONCE** (it's idempotent, you can run it multiple times without issues).

---

## Workflows

### First Time (Initial Setup)

```bash
# Set environment variables
export GCP_PROJECT_ID=my-gcp-project
export GCP_REGION=us-central1  # Optional, default: us-central1

# Option A: Fully automatic
task init

# Option B: Step by step
task gcp:auth              # 1. Authenticate with GCP
task gcp:set-project       # 2. Configure project
task bootstrap             # 3. Create bucket and KMS (one-time only)
task deps:install          # 4. Install Python dependencies
task pulumi:login          # 5. Login to Pulumi with GCS
task pulumi:init-stack     # 6. Create "dev" stack with KMS
task pulumi:config         # 7. Configure project and region
```

### Daily Development

```bash
# Edit code in infra/__main__.py
# ...

# View changes without applying
task pulumi:preview

# Apply changes
task pulumi:up

# View outputs
task pulumi:output
```

### Create New Environment (Staging/Prod)

```bash
# Option 1: Same GCP project, different stacks
task pulumi:init-stack STACK=staging
task pulumi:select STACK=staging
task pulumi:config
task pulumi:up

# Option 2: Different GCP project
export GCP_PROJECT_ID=my-prod-project
task pulumi:init-stack STACK=prod
task pulumi:config  # Configure gcp:project with the new project
task pulumi:up
```

---

## Main Commands

| Command | When to Use | Frequency |
|---------|-------------|-----------|
| `task bootstrap` | Create bucket and KMS | Once only |
| `task init` | Complete initial setup | Once only |
| `task pulumi:preview` | View changes without applying | Always before up |
| `task pulumi:up` | Deploy infrastructure | Every time you change code |
| `task pulumi:destroy` | Delete all resources | When you want to clean up |
| `task pulumi:output` | View exported values | When you need info |

---

## Complete Task List

```bash
task --list
```

### Bootstrap (One-time only)
- `task bootstrap` - Create GCS bucket and KMS for Pulumi
- `task bootstrap:check-env` - Verify environment variables
- `task bootstrap:enable-apis` - Enable GCP APIs
- `task bootstrap:create-kms` - Create KMS keyring and key
- `task bootstrap:create-bucket` - Create state bucket
- `task bootstrap:show-config` - Show configuration

### Pulumi Operations (Daily use)
- `task pulumi:login` - Login to GCS backend
- `task pulumi:init-stack STACK=name` - Create new stack
- `task pulumi:select STACK=name` - Switch stack
- `task pulumi:config` - Configure stack
- `task pulumi:preview` - View changes
- `task pulumi:up` - Deploy
- `task pulumi:destroy` - Destroy
- `task pulumi:refresh` - Refresh state
- `task pulumi:output` - View outputs

### GCP
- `task gcp:auth` - Authenticate with GCP
- `task gcp:set-project` - Configure project

### Dependencies
- `task deps:install` - Install dependencies
- `task deps:install-dev` - Install dependencies + dev tools

---

## Frequently Asked Questions

### Can I run `task bootstrap` multiple times?

Yes, it's idempotent. If the bucket and KMS already exist, it will notify you and continue.

### Are the bucket and KMS managed by Pulumi?

No. They are infrastructure **for** Pulumi, not **by** Pulumi. They are created manually via `task bootstrap`.

### Can I use multiple GCP projects?

Yes. Change `GCP_PROJECT_ID` before running `task pulumi:config` on each stack:

```bash
# Dev stack
export GCP_PROJECT_ID=dev-project
task pulumi:select STACK=dev
task pulumi:config

# Prod stack
export GCP_PROJECT_ID=prod-project
task pulumi:select STACK=prod
task pulumi:config
```

The **state bucket stays in a single project** (the one you used for bootstrap).

### Where is my Pulumi state?

```bash
gsutil ls -r gs://{your-project}-pulumi-state
```

### How do I add secrets?

```bash
cd infra
pulumi config set --secret dbPassword "my-password"
```

It is automatically encrypted with KMS and saved in `Pulumi.{stack}.yaml`.

---

## Project Structure

```
cloud-monorepo/
├── README.md                 # Main documentation index
├── docs/
│   ├── QUICKSTART.md         # This guide
│   └── PULUMI-GCP-BACKEND.md # Detailed documentation
├── Taskfile.yml              # Automation (bootstrap, pulumi, etc.)
├── mise.toml                 # Tooling (python, go, pulumi, gcloud)
├── .gitignore                # Excludes sensitive files
│
└── infra/                    # Pulumi infrastructure
    ├── Pulumi.yaml           # Project configuration
    ├── Pipfile               # Python dependencies
    ├── __main__.py           # Infrastructure code
    ├── Pulumi.dev.yaml       # Dev stack config (generated)
    └── README.md             # Pulumi docs
```

---

## Troubleshooting

### Error: "GCP_PROJECT_ID not set"

```bash
export GCP_PROJECT_ID=your-project
```

### Error: "permission denied" when accessing bucket

```bash
gcloud auth application-default login
```

### View which backend I'm using

```bash
cd infra
pulumi whoami -v
```

### Switch backend

```bash
pulumi logout
task pulumi:login
```

---

## More Information

- [PULUMI-GCP-BACKEND.md](PULUMI-GCP-BACKEND.md) - Complete backend guide
- [../infra/README.md](../infra/README.md) - Pulumi documentation
- [Pulumi GCP Docs](https://www.pulumi.com/docs/clouds/gcp/)
