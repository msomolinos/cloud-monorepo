# Cloud Monorepo

Infrastructure and application monorepo on GCP using Pulumi, Python, and Go.

## 🚀 Quick Start

### Local Development Setup

```bash
# 1. Install mise (version manager)
curl https://mise.run | sh

# 2. Install all project tools (Python, Go, gcloud, Pulumi, etc.)
mise trust && mise install

# 3. Configure GCP project
export GCP_PROJECT_ID=your-gcp-project

# 4. Complete initialization (auth + bootstrap + setup)
task init
```

### CI/CD Setup (GitHub Actions)

After local setup, configure CI/CD with Workload Identity Federation:

```bash
# Set your GitHub organization and repository
export GITHUB_ORG=your-github-org
export GITHUB_REPO=your-repo-name

# Run WIF setup (one-time)
task wif:setup
```

This will output the GitHub Actions workflow configuration to add to your `.github/workflows/deploy.yml`.

**First time?** → Read the [Quick Start Guide](docs/QUICKSTART.md)

---

## 📚 Documentation

Documentation is organized by levels:

### Level 1: Getting Started (Read This First)
- **[docs/QUICKSTART.md](docs/QUICKSTART.md)** - Quick guide to get started in 5 minutes
  - Essential commands
  - Basic workflows
  - Common troubleshooting

### Level 2: Understanding (Deep Dive)
- **[docs/PULUMI-GCP-BACKEND.md](docs/PULUMI-GCP-BACKEND.md)** - How GCP Backend + KMS works
  - System architecture
  - Detailed step-by-step
  - Secrets management
  - Multiple environments

### Level 3: Reference (Lookup)
- **[docs/PULUMI_TASKS.md](docs/PULUMI_TASKS.md)** - Pulumi tasks reference
  - All available Pulumi commands
  - Stack parameter usage
  - Common workflows
  - Best practices
- **[infra/README.md](infra/README.md)** - Pulumi infrastructure code
  - Code structure
  - Adding new resources
  - Development guidelines

### Level 4: Contributing
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - How to contribute
  - Development workflow
  - Code quality standards
  - Pull request process
- **[COMMIT_CONVENTION.md](COMMIT_CONVENTION.md)** - Commit message format
  - Conventional Commits specification
  - Examples and validation

### Level 5: Automated Tasks
- **`task --list`** - See all available tasks
- **[Taskfile.yml](Taskfile.yml)** - Complete automation

---

## 🛠️ Tech Stack

| Category | Tool | Purpose |
|----------|------|---------|
| **Tooling** | [mise](https://mise.jdx.dev/) | Version management (Python, Go, gcloud, etc.) |
| **Task Runner** | [Taskfile](https://taskfile.dev/) | Task automation (bootstrap, deploy, etc.) |
| **IaC** | [Pulumi](https://www.pulumi.com/) | Infrastructure as Code (Python) |
| **Cloud** | [GCP](https://cloud.google.com/) | Cloud provider |
| **State** | GCS + KMS | State backend + secrets encryption |
| **Languages** | Python, Go | Infrastructure and applications |

---

## 📁 Project Structure

```
cloud-monorepo/
├── README.md                     # ← You are here (main index)
│
├── docs/                         # Documentation
│   ├── QUICKSTART.md             # Quick start guide
│   └── PULUMI-GCP-BACKEND.md     # Detailed backend documentation
│
├── backend/                      # Backend applications
│   └── api/                      # Go backend API
│       ├── Taskfile.yml          # Backend API tasks
│       ├── go.mod                # Go module
│       └── main.go               # API entry point
│
├── mise.toml                     # Tool configuration
├── Taskfile.yml                  # Automated tasks (includes backend/api)
├── .gitignore                    # Git exclusions
│
└── infra/                        # Pulumi infrastructure
    ├── README.md                 # Pulumi docs
    ├── Pulumi.yaml               # Project configuration
    ├── Pipfile                   # Python dependencies
    ├── __main__.py               # Infrastructure code
    └── Pulumi.{stack}.yaml       # Stack configuration (dev, prod, etc.)
```

---

## 🎯 Main Workflows

### First Time (Complete Setup)
```bash
export GCP_PROJECT_ID=your-gcp-project
task init  # Authentication + Bootstrap + Deploy
```

### Daily Development
```bash
# Edit infra/__main__.py
task pulumi:preview  # See changes
task pulumi:up       # Apply changes
```

### Create New Environment
```bash
task pulumi:init-stack STACK=staging
task pulumi:select STACK=staging
task pulumi:config
task pulumi:up
```

### View Deployed Resources
```bash
task pulumi:output
```

---

## 🔑 Key Concepts

### Bootstrap
**One-time** process that creates infrastructure for Pulumi:
- GCS bucket for state: `{project}-pulumi-state`
- KMS for secrets encryption: `pulumi-secrets/pulumi-encryption-key`

```bash
task bootstrap
```

### Stacks
Different environments (dev, staging, prod) sharing the same code:
```bash
task pulumi:init-stack STACK=dev
task pulumi:init-stack STACK=prod
```

### GCS Backend
Pulumi state is stored in GCS (not locally):
- ✅ Team collaboration
- ✅ Automatic versioning
- ✅ Durability and availability

### Secrets with KMS
Secrets are automatically encrypted with GCP KMS:
```bash
pulumi config set --secret dbPassword "my-password"
```

---

## 📋 Essential Commands

| Command | Description |
|---------|-------------|
| `task --list` | See all available tasks |
| `task bootstrap` | Create bucket and KMS (once) |
| `task pulumi:preview` | See changes without applying |
| `task pulumi:up` | Deploy infrastructure |
| `task pulumi:destroy` | Destroy all resources |
| `mise install` | Install tools (Python, Go, etc.) |

### Backend API Commands

All backend API tasks are namespaced under `api:`:

| Command | Description |
|---------|-------------|
| `task api:run` | Run the Go backend API server |
| `task api:build` | Build the backend API binary |
| `task api:test` | Run all Go tests |
| `task api:fmt` | Format Go code |
| `task api:lint` | Run linting checks |
| `task api:mod:tidy` | Tidy Go module dependencies |
| `task api:health` | Check if API is running and healthy |

See `task api: --list` for all available backend API tasks, or check [backend/api/README.md](backend/api/README.md) for detailed documentation.

See more in [docs/QUICKSTART.md](docs/QUICKSTART.md)

---

## 🔧 Tool Setup

### Mise (Version Management)
```bash
# Install mise
curl https://mise.run | sh

# Install all project tools
mise trust
mise install
```

This automatically installs:
- Python 3.12
- Go 1.25
- Pulumi
- gcloud CLI
- Taskfile

### Verify Installation
```bash
mise list
python --version
go version
pulumi version
gcloud version
task --version
```

---

## 🌍 Multiple Environments

### Option 1: One GCP Project, Multiple Stacks
Use the same GCP project for all environments:
```bash
export GCP_PROJECT_ID=my-project
task pulumi:init-stack STACK=dev
task pulumi:init-stack STACK=staging
task pulumi:init-stack STACK=prod
```

Resources are differentiated by prefix: `dev-bucket`, `staging-bucket`, etc.

### Option 2: Multiple GCP Projects
Each environment in a separate GCP project (more secure):
```bash
# Dev
export GCP_PROJECT_ID=my-project-dev
task pulumi:init-stack STACK=dev
task pulumi:config

# Prod
export GCP_PROJECT_ID=my-project-prod
task pulumi:init-stack STACK=prod
task pulumi:config
```

More details in [docs/PULUMI-GCP-BACKEND.md](docs/PULUMI-GCP-BACKEND.md)

---

## 🐛 Troubleshooting

### Error: "GCP_PROJECT_ID not set"
```bash
export GCP_PROJECT_ID=your-gcp-project
```

### Error: "permission denied"
```bash
gcloud auth application-default login
```

### See which backend I'm using
```bash
cd infra
pulumi whoami -v
```

### More common issues
See [docs/QUICKSTART.md - Troubleshooting](docs/QUICKSTART.md#troubleshooting)

---

## 📖 Additional Resources

- [Pulumi GCP Documentation](https://www.pulumi.com/docs/clouds/gcp/)
- [Pulumi Python API](https://www.pulumi.com/docs/languages-sdks/python/)
- [GCP Documentation](https://cloud.google.com/docs)
- [Taskfile Documentation](https://taskfile.dev/)
- [Mise Documentation](https://mise.jdx.dev/)

---

## 🤝 Contributing

We welcome contributions! Please follow our guidelines:

1. **Read the guides**
   - [CONTRIBUTING.md](CONTRIBUTING.md) - Development workflow and standards
   - [COMMIT_CONVENTION.md](COMMIT_CONVENTION.md) - Commit message format

2. **Set up pre-commit hooks**
   ```bash
   git init  # If not already a git repo
   task precommit:install
   ```

3. **Follow the workflow**
   ```bash
   # Create feature branch
   git checkout -b feat/my-feature

   # Make changes and format
   task format
   task lint

   # Commit with conventional format
   git commit -m "feat(scope): description"

   # Push and create PR
   git push origin feat/my-feature
   ```

4. **Code quality**
   - Pre-commit hooks run automatically
   - All commits must follow [Conventional Commits](COMMIT_CONVENTION.md)
   - Code must pass linting and formatting checks

---

## 📄 License

[Specify your license here]

---

## 🗺️ Reading Roadmap

**If you're new:**
1. Read this README (general overview)
2. Follow [docs/QUICKSTART.md](docs/QUICKSTART.md) to get started
3. Check [docs/PULUMI-GCP-BACKEND.md](docs/PULUMI-GCP-BACKEND.md) when you need to understand how it works

**If you already know the project:**
- Use `task --list` to see available tasks
- Check [infra/README.md](infra/README.md) for Pulumi reference
