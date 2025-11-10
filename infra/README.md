# GCP Infrastructure with Pulumi

This directory contains Infrastructure as Code for GCP using Pulumi and Python.

## Project Structure

```
infra/
├── __main__.py              # Main entry point - imports all modules
├── config.py                # Shared configuration (project, region, labels)
├── resources/               # Resource modules organized by service
│   ├── __init__.py
│   └── storage.py           # GCS buckets (includes exports)
├── Pulumi.yaml              # Pulumi project configuration
├── Pipfile                  # Python dependencies
└── README.md                # This file
```

### Adding New Resources

To add new resource types (e.g., Cloud Run, Pub/Sub):

1. Create a new file in `resources/` (e.g., `resources/cloudrun.py`)
2. Import shared config: `from config import project, region, common_labels`
3. Define your resources and exports in the same file
4. Import the module in `resources/__init__.py`

Example:
```python
# resources/cloudrun.py
import pulumi
import pulumi_gcp as gcp
from config import project, region, common_labels

service = gcp.cloudrun.Service("example", ...)
pulumi.export("service_url", service.statuses[0].url)
```

## Quick Start

### Using Task (Recommended)

From the project root:

```bash
# Complete initialization (first time)
task init

# Preview infrastructure changes
task pulumi:preview

# Deploy infrastructure
task pulumi:up

# Run code quality checks
task lint

# Format code
task format

# Run pre-commit hooks
task precommit:run
```

### Manual Setup

1. **Install Dependencies**
   ```bash
   cd infra
   pipenv install --dev
   ```

2. **Authenticate with GCP**
   ```bash
   gcloud auth login
   gcloud auth application-default login
   ```

3. **Set Environment Variables**
   ```bash
   export GCP_PROJECT_ID=your-project-id
   ```

4. **Initialize Pulumi**
   ```bash
   task pulumi:login
   task pulumi:init-stack
   task pulumi:config
   ```

5. **Deploy**
   ```bash
   task pulumi:up
```

## Code Quality

This project uses pre-commit hooks to maintain code quality:

- **Black**: Python code formatting
- **isort**: Import sorting
- **Pylint**: Python linting
- **MyPy**: Static type checking
- **YAML linting**: Configuration file validation

Pre-commit hooks run automatically on `git commit`. To run manually:

```bash
task precommit:run
```

## Common Commands

### Task Commands (Recommended)

| Command | Description |
|---------|-------------|
| `task pulumi:preview` | Preview infrastructure changes |
| `task pulumi:up` | Deploy/update infrastructure |
| `task pulumi:destroy` | Tear down all resources |
| `task pulumi:output` | Show exported outputs |
| `task lint` | Run code quality checks |
| `task format` | Auto-format code |
| `task precommit:run` | Run all pre-commit hooks |

### Direct Pulumi Commands

| Command | Description |
|---------|-------------|
| `pipenv run pulumi preview` | Preview changes |
| `pipenv run pulumi up` | Deploy infrastructure |
| `pipenv run pulumi destroy` | Tear down resources |
| `pipenv run pulumi stack` | Show current stack info |
| `pipenv run pulumi stack output` | Show exported outputs |

## Working with Multiple Stacks

Create different stacks for different environments:

```bash
# Create staging stack
pulumi stack init staging
pulumi config set gcp:project your-staging-project-id

# Create production stack
pulumi stack init prod
pulumi config set gcp:project your-prod-project-id

# Switch between stacks
pulumi stack select dev
pulumi stack select staging
pulumi stack select prod
```

## Configuration Management

### Required Configuration
```bash
pulumi config set gcp:project YOUR_PROJECT_ID
```

### Optional Configuration
```bash
pulumi config set gcp:region us-central1
```

### Secrets (e.g., API keys)
```bash
pulumi config set --secret myApiKey YOUR_SECRET_VALUE
```

## GCP APIs You May Need to Enable

Pulumi will prompt you to enable these as needed:
- Cloud Resource Manager API
- Cloud Storage API
- Cloud Run API
- Compute Engine API
- Cloud Functions API
- Cloud SQL Admin API

Enable manually:
```bash
gcloud services enable storage.googleapis.com
gcloud services enable run.googleapis.com
gcloud services enable compute.googleapis.com
```

## Useful Pulumi + Python Patterns

### Import Resources
```python
import pulumi
import pulumi_gcp as gcp

config = pulumi.Config()
```

### Create Resources
```python
bucket = gcp.storage.Bucket("my-bucket", location="US")
```

### Resource Dependencies
```python
# Implicit dependency (using output)
service = gcp.cloudrun.Service("app", template=...)
iam = gcp.cloudrun.ServiceIamMember(
    "invoker",
    service=service.name,  # Implicit dependency
    ...
)

# Explicit dependency
resource_b = SomeResource(
    "b",
    opts=pulumi.ResourceOptions(depends_on=[resource_a])
)
```

### Outputs
```python
pulumi.export("bucket_name", bucket.name)
```

### Stack References (use outputs from other stacks)
```python
infra_stack = pulumi.StackReference("myorg/myproject/infra-dev")
bucket_name = infra_stack.get_output("bucket_name")
```

## Troubleshooting

### Authentication Issues
```bash
gcloud auth application-default login
gcloud config list
```

### State Issues
```bash
pulumi stack export > backup.json
pulumi refresh
```

### View Current State
```bash
pulumi stack --show-ids
```

## Resources

- [Pulumi GCP Documentation](https://www.pulumi.com/docs/clouds/gcp/)
- [Pulumi Python API](https://www.pulumi.com/docs/languages-sdks/python/)
- [GCP Python Examples](https://github.com/pulumi/examples/tree/master/gcp-py)
- [Pulumi Registry - GCP](https://www.pulumi.com/registry/packages/gcp/)
