# Commit Message Convention

This project follows [Conventional Commits](https://www.conventionalcommits.org/) specification.

## Quick Reference

### Format
```
<type>(<scope>): <subject>
```

### Types

| Type | Description | Example |
|------|-------------|---------|
| `feat` | New feature | `feat(storage): add bucket lifecycle rules` |
| `fix` | Bug fix | `fix(infra): correct KMS region` |
| `docs` | Documentation | `docs: update setup instructions` |
| `style` | Code formatting | `style: format with black` |
| `refactor` | Code restructuring | `refactor(config): centralize settings` |
| `perf` | Performance | `perf(storage): optimize bucket queries` |
| `test` | Tests | `test: add storage unit tests` |
| `build` | Build system | `build: update dependencies` |
| `ci` | CI/CD changes | `ci: add pre-commit workflow` |
| `chore` | Maintenance | `chore: update .gitignore` |

### Scopes (Optional)

Common scopes in this project:
- `infra` - Infrastructure code (Pulumi)
- `storage` - GCS buckets
- `network` - Networking resources
- `ci` - CI/CD configuration
- `deps` - Dependencies
- `config` - Configuration files

## Rules

1. **Subject**: imperative, lowercase, no period, max 72 chars
2. **Type**: must be from the list above
3. **Scope**: optional, use lowercase
4. **Breaking changes**: add `!` after type/scope

## Examples

### Simple commits
```bash
feat(storage): add lifecycle rules to example bucket
fix(infra): correct region configuration for KMS
docs: add commit convention guide
chore: update pre-commit hooks
```

### With breaking change
```bash
refactor(config)!: change common_labels to function

BREAKING CHANGE: common_labels is now a function.
Update all imports to call common_labels() instead.
```

### Multi-line with body
```bash
feat(network): add VPC and subnet configuration

Implements the networking layer required for Cloud Run services.
Includes VPC, subnets, and firewall rules.

Closes #42
```

## Validation

Pre-commit hooks automatically validate commit messages.

```bash
# ❌ Invalid
git commit -m "updated files"
git commit -m "Fixed bug"

# ✅ Valid
git commit -m "chore: update configuration files"
git commit -m "fix(storage): resolve bucket permission issue"
```

## Tools

The validation is performed by:
- `conventional-pre-commit` hook
- Configured in `.pre-commit-config.yaml`
- Installed via `task precommit:install`

## Bypass (Emergency Only)

```bash
git commit --no-verify -m "emergency fix"
```

**Warning**: Only use `--no-verify` in exceptional circumstances.

## Benefits

- 🔍 **Searchable history**: `git log --grep="^feat"`
- 📋 **Auto-changelog**: Generate changelogs automatically
- 🤖 **Semantic versioning**: Automated version bumps
- 📖 **Clear history**: Easy to understand project evolution

## Learn More

- [Conventional Commits](https://www.conventionalcommits.org/)
- [Contributing Guide](./CONTRIBUTING.md)
