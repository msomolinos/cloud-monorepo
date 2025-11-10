# Pulumi Tasks Reference

Quick reference for all Pulumi tasks. See [main README](../README.md) for project overview.

## 🎯 Stack Parameter

**All Pulumi tasks accept an optional `STACK` parameter:**

```bash
# Use currently selected stack
task pulumi:up

# Specify stack explicitly
task pulumi:up STACK=dev
task pulumi:up STACK=staging
task pulumi:up STACK=prod
```

## 📋 Quick Reference

### Setup & Configuration
| Task | Description | Example |
|------|-------------|---------|
| `pulumi:login` | Login to GCS backend | `task pulumi:login` |
| `pulumi:init-stack` | Create/select stack | `task pulumi:init-stack STACK=staging` |
| `pulumi:select` | Select existing stack | `task pulumi:select STACK=prod` |
| `pulumi:config` | Configure stack | `task pulumi:config` |

### Inspection
| Task | Description | Example |
|------|-------------|---------|
| `pulumi:preview` | Preview changes | `task pulumi:preview STACK=dev` |
| `pulumi:output` | Show outputs | `task pulumi:output STACK=prod` |
| `pulumi:refresh` | Refresh state | `task pulumi:refresh STACK=staging` |

### Deployment
| Task | Description | Use For |
|------|-------------|---------|
| `pulumi:up` | Deploy (auto-approve) | Development |
| `pulumi:up-safe` | Deploy (with confirmation) | Production |

### Destruction
| Task | Description | Safety |
|------|-------------|--------|
| `pulumi:destroy` | Destroy resources (confirm) | ✅ Safe |
| `pulumi:destroy-yes` | Destroy resources (auto) | ⚠️ Dangerous |
| `pulumi:stack-rm` | Remove stack (confirm) | ✅ Safe |
| `pulumi:stack-rm-yes` | Remove stack (auto) | ⚠️ Dangerous |

## 🚀 Common Workflows

### Create New Environment
```bash
task pulumi:init-stack STACK=staging
task pulumi:config
task pulumi:preview STACK=staging
task pulumi:up STACK=staging
```

### Deploy to Multiple Environments
```bash
# Dev (fast)
task pulumi:up STACK=dev

# Staging (fast)
task pulumi:up STACK=staging

# Prod (safe)
task pulumi:up-safe STACK=prod
```

### Clean Up Environment
```bash
task pulumi:destroy STACK=dev
task pulumi:stack-rm STACK=dev
```

## 💡 Best Practices

- ✅ Always preview first: `task pulumi:preview STACK=<name>`
- ✅ Use explicit stack names to avoid ambiguity
- ✅ Use `up-safe` for production deployments
- ✅ Verify current stack: `cd infra && pipenv run pulumi stack`

## 📖 Related Documentation

- [Main README](../README.md) - Project overview
- [Pulumi Infrastructure Guide](../infra/README.md) - Infrastructure code details
- [GCP Backend Guide](PULUMI-GCP-BACKEND.md) - Backend configuration
- [Quick Start](QUICKSTART.md) - Getting started guide
