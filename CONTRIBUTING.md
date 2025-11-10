# Contributing to Cloud Monorepo

Thank you for contributing! This guide will help you get started.

## Table of Contents

- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Code Quality](#code-quality)
- [Commit Guidelines](#commit-guidelines)
- [Pull Request Process](#pull-request-process)

## Getting Started

### Prerequisites

- [mise](https://mise.jdx.dev/) - Development environment manager
- Git
- GCP account (for infrastructure changes)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd cloud-monorepo
   ```

2. **Install development tools**
   ```bash
   mise install
   ```

3. **Set up environment variables**
   ```bash
   export GCP_PROJECT_ID=your-project-id
   ```

4. **Initialize project** (first time only)
   ```bash
   task init
   ```

## Development Workflow

### 1. Create a Feature Branch

```bash
git checkout -b feat/my-feature
# or
git checkout -b fix/bug-description
```

### 2. Make Changes

Follow the project structure:
```
infra/
├── resources/
│   └── your_service.py  # Add new resources here
└── config.py            # Update shared config if needed
```

### 3. Test Your Changes

```bash
# Format code
task format

# Run linting
task lint

# Preview infrastructure changes
task pulumi:preview
```

### 4. Commit Changes

Follow [Conventional Commits](./COMMIT_CONVENTION.md):

```bash
git add .
git commit -m "feat(storage): add new bucket configuration"
```

Pre-commit hooks will automatically:
- Format your code
- Run linters
- Validate commit message format

### 5. Push and Create PR

```bash
git push origin feat/my-feature
```

Then create a Pull Request on GitHub/GitLab.

## Code Quality

### Pre-commit Hooks

Automatically run on every commit:

- **Black**: Python code formatting
- **isort**: Import sorting
- **Pylint**: Python linting
- **MyPy**: Type checking
- **YAML lint**: Configuration validation
- **Conventional Commits**: Message validation

Install hooks:
```bash
task precommit:install
```

Run manually:
```bash
task precommit:run
```

### Python Code Standards

#### Infrastructure Code (Pulumi)

```bash
# Format code with Black
task format

# Lint Python code
task lint

# Type check with MyPy
cd infra && pipenv run mypy .
```

#### Code Style

- Follow [PEP 8](https://pep8.org/)
- Use type hints
- Write docstrings for public functions
- Keep functions small and focused
- Use meaningful variable names

Example:
```python
def create_bucket(name: str, **kwargs) -> gcp.storage.Bucket:
    """
    Create a GCS bucket with standard configuration

    Args:
        name: Bucket name suffix
        **kwargs: Additional bucket arguments

    Returns:
        GCS Bucket resource
    """
    # Implementation
```

## Commit Guidelines

This project uses **Conventional Commits**. See [COMMIT_CONVENTION.md](./COMMIT_CONVENTION.md) for details.

### Quick Format

```
<type>(<scope>): <subject>
```

### Examples

```bash
feat(storage): add lifecycle rules to buckets
fix(infra): correct KMS region configuration
docs: update contributing guide
chore: update dependencies
```

### Commit Message Validation

Pre-commit hooks will reject invalid commit messages:

```bash
# ❌ Invalid
git commit -m "fixed stuff"

# ✅ Valid
git commit -m "fix(storage): resolve bucket permission issue"
```

## Pull Request Process

### Before Submitting

1. ✅ Code is formatted (`task format`)
2. ✅ All linters pass (`task lint`)
3. ✅ Infrastructure preview looks correct (`task pulumi:preview`)
4. ✅ Commits follow conventional format
5. ✅ Documentation is updated if needed

### PR Title

Use the same format as commit messages:

```
feat(storage): add bucket lifecycle configuration
```

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] New feature
- [ ] Bug fix
- [ ] Documentation
- [ ] Refactoring
- [ ] Infrastructure change

## Testing
- [ ] Ran `task lint`
- [ ] Ran `task pulumi:preview`
- [ ] Tested locally

## Screenshots (if applicable)

## Related Issues
Closes #123
```

### Review Process

1. Code review by maintainers
2. CI checks must pass
3. At least one approval required
4. Squash and merge with conventional commit message

## Infrastructure Changes

### Adding New Resources

1. Create new file in `infra/resources/`
   ```python
   # infra/resources/cloudrun.py
   import pulumi
   from config import project, region, common_labels

   service = gcp.cloudrun.Service(...)
   pulumi.export("service_url", service.url)
   ```

2. Import in `infra/resources/__init__.py`
   ```python
   from . import storage, cloudrun
   ```

3. Test with preview
   ```bash
   task pulumi:preview
   ```

### Configuration Changes

Update `infra/config.py` for shared settings:
```python
# Add new common configuration
backup_retention_days = 7
```

## Questions?

- Check existing documentation
- Review [README.md](./README.md)
- Review [COMMIT_CONVENTION.md](./COMMIT_CONVENTION.md)
- Ask in issues or discussions

## Code of Conduct

- Be respectful and constructive
- Follow project conventions
- Help others learn and grow
