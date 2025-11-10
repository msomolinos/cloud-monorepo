# Pulumi with GCP Backend and KMS

Complete guide on using GCS (Google Cloud Storage) for Pulumi state and GCP KMS for secrets management.

## Why GCP Backend + KMS?

### GCS Backend (Google Cloud Storage)
- **Centralized state**: Pulumi state stored in GCS instead of locally
- **Team collaboration**: Everyone accesses the same state
- **Versioning**: GCS maintains state versions for recovery
- **Durability**: High availability and data durability

### GCP KMS (Key Management Service)
- **No manual passphrases**: No need to remember or share passphrases
- **Secure secrets**: Secrets encrypted with GCP-managed keys
- **Access control**: GCP IAM controls secret access
- **Auditing**: Complete logging of key accesses

## Architecture

```
┌─────────────────────────────────────────────┐
│  Developer executes: pulumi up              │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│  GCS Bucket: {project-id}-pulumi-state      │
│  - Stores Pulumi state                      │
│  - Versioning enabled                       │
│  - Lifecycle: keeps 10 versions             │
└────────────────┬────────────────────────────┘
                 │
                 │ Secret encryption
                 ▼
┌─────────────────────────────────────────────┐
│  GCP KMS                                    │
│  - Keyring: pulumi-secrets                  │
│  - Key: pulumi-encryption-key               │
│  - Encrypts/decrypts secrets automatically  │
└─────────────────────────────────────────────┘
```

---

## Complete Setup Guide

### Step 1: Set Environment Variables

```bash
export GCP_PROJECT_ID=your-gcp-project
export GCP_REGION=us-central1  # Optional, default: us-central1
```

**What this does:**
- Defines the GCP project where resources will be created
- Defines the region for bucket and KMS keys

---

### Step 2: Run Bootstrap

```bash
task bootstrap
```

**This task performs:**

1. **Verifies environment** (`bootstrap:check-env`)
   - Confirms `GCP_PROJECT_ID` is set

2. **Enables GCP APIs** (`bootstrap:enable-apis`)
   - `storage.googleapis.com` - For GCS buckets
   - `cloudkms.googleapis.com` - For KMS keys

3. **Creates KMS** (`bootstrap:create-kms`)
   - Keyring: `pulumi-secrets`
   - Key: `pulumi-encryption-key`

4. **Creates GCS Bucket** (`bootstrap:create-bucket`)
   - Name: `{GCP_PROJECT_ID}-pulumi-state`
   - Versioning enabled
   - Lifecycle: keeps last 10 versions

**Expected output:**
```
════════════════════════════════════════════════════════════
🎉 Bootstrap Complete! Backend infrastructure ready
════════════════════════════════════════════════════════════

📦 Backend URL: gs://your-project-pulumi-state
🔐 KMS Key: projects/your-project/locations/us-central1/...
```

---

### Step 3: Install Dependencies

```bash
task deps:install
```

Installs Pulumi SDK and GCP provider via pipenv.

---

### Step 4: Login to Pulumi

```bash
task pulumi:login
```

Configures Pulumi to use GCS backend. From now on, all state is saved in GCS.

**Manual equivalent:**
```bash
cd infra
pulumi login gs://your-project-pulumi-state
```

---

### Step 5: Initialize Stack with KMS

```bash
task pulumi:init-stack STACK=dev
```

**What this does:**
1. Gets KMS key resource name
2. Creates stack "dev" with KMS encryption
3. All secrets will be encrypted with KMS

**Parameters:**
- `STACK=dev` - Use any name (dev, staging, prod)

**Manual equivalent:**
```bash
cd infra
KMS_KEY=$(gcloud kms keys describe pulumi-encryption-key \
  --keyring=pulumi-secrets \
  --location=us-central1 \
  --project=$GCP_PROJECT_ID \
  --format="value(name)")

pulumi stack init dev --secrets-provider="gcpkms://$KMS_KEY"
```

---

### Step 6: Configure Stack

```bash
task pulumi:config
```

**What this does:**
- Sets `gcp:project` to your GCP project
- Sets `gcp:region` to your region
- Saves config to `Pulumi.dev.yaml`

**Example `Pulumi.dev.yaml`:**
```yaml
config:
  gcp:project: your-gcp-project
  gcp:region: us-central1
```

---

## Daily Operations

### Deploy Infrastructure

```bash
task pulumi:up
```

**Process:**
1. Reads code in `infra/__main__.py`
2. Compares with current state in GCS
3. Shows planned changes
4. Asks for confirmation
5. Applies changes
6. Saves new state to GCS

---

### Preview Changes

```bash
task pulumi:preview
```

Shows what would change without applying. Always run before `up`.

---

### View Outputs

```bash
task pulumi:output
```

Shows exported values (bucket names, URLs, etc.).

---

### Destroy Infrastructure

```bash
task pulumi:destroy
```

Removes all Pulumi-managed resources. Asks for confirmation.

---

### Switch Stacks

```bash
task pulumi:select STACK=staging
```

Each stack has its own state and configuration.

---

## Working with Multiple Stacks

### Create Additional Stacks

```bash
# Staging
task pulumi:init-stack STACK=staging
task pulumi:select STACK=staging
task pulumi:config
task pulumi:up

# Production
task pulumi:init-stack STACK=prod
task pulumi:select STACK=prod
task pulumi:config
task pulumi:up
```

### List All Stacks

```bash
cd infra
pulumi stack ls
```

**Example output:**
```
NAME       LAST UPDATE  RESOURCE COUNT
dev*       2 hours ago  3
staging    1 day ago    5
prod       never        0
```

---

## Secret Management with KMS

### Set a Secret

```bash
cd infra
pulumi config set --secret dbPassword "my-secure-password"
```

**What happens:**
1. Pulumi takes the value
2. Calls GCP KMS to encrypt it
3. Saves encrypted value to `Pulumi.dev.yaml`
4. Original value is NEVER stored in plain text

**In `Pulumi.dev.yaml`:**
```yaml
config:
  cloud-monorepo-infra:dbPassword:
    secure: AAABAJylqW8N...  # Encrypted by KMS
```

### Use Secret in Code

```python
# infra/__main__.py
config = pulumi.Config()
db_password = config.require_secret("dbPassword")

# Automatically decrypted when used
database = gcp.sql.DatabaseInstance(
    "db",
    settings={
        "rootPassword": db_password,  # Auto-decrypted
    }
)
```

---

## Complete Workflow Example

```bash
# 1. One-time setup
export GCP_PROJECT_ID=your-project
task init  # Does: auth + bootstrap + login + init + config

# 2. Daily development
cd infra
# Edit __main__.py
task pulumi:preview
task pulumi:up

# 3. Create new environment
task pulumi:init-stack STACK=staging
task pulumi:select STACK=staging
task pulumi:config
task pulumi:up
```

---

## Verification and Troubleshooting

### Verify Backend Configuration

```bash
cd infra
pulumi whoami -v
```

**Expected:**
```
User: organization/user
Backend URL: gs://your-project-pulumi-state
```

### View State in GCS

```bash
gsutil ls -r gs://your-project-pulumi-state
```

**You'll see:**
```
.pulumi/stacks/cloud-monorepo-infra/dev.json
.pulumi/stacks/cloud-monorepo-infra/staging.json
```

### View Bucket Versions

```bash
gsutil ls -la gs://your-project-pulumi-state
```

### Check KMS Permissions

```bash
gcloud kms keys get-iam-policy pulumi-encryption-key \
  --keyring=pulumi-secrets \
  --location=us-central1 \
  --project=$GCP_PROJECT_ID
```

### Refresh State

If state is out of sync:
```bash
task pulumi:refresh
```

---

## Security Best Practices

### 1. Access Control

**State bucket:**
```bash
# Grant access to specific users only
gsutil iam ch user:developer@example.com:objectViewer \
  gs://your-project-pulumi-state
```

**KMS:**
```bash
# Grant encryption/decryption permission
gcloud kms keys add-iam-policy-binding pulumi-encryption-key \
  --keyring=pulumi-secrets \
  --location=us-central1 \
  --member="user:developer@example.com" \
  --role="roles/cloudkms.cryptoKeyEncrypterDecrypter"
```

### 2. Git Exclusions

`.gitignore` already excludes:
- `.pulumi-backend.env` - Backend configuration
- `Pipfile.lock` - Dependency locks

**Do commit:**
- `Pulumi.yaml` - Project config
- `Pulumi.*.yaml` - Stack configs (secrets are encrypted!)
- `__main__.py` - Infrastructure code

### 3. Separate Stacks per Environment

```bash
# Development
task pulumi:init-stack STACK=dev

# Staging
task pulumi:init-stack STACK=staging

# Production (ideally separate GCP project)
export GCP_PROJECT_ID=your-project-prod
task pulumi:init-stack STACK=prod
```

### 4. Bucket Lifecycle

Bucket is configured to:
- Keep last 10 versions per file
- Auto-delete old versions
- Prevents infinite accumulation

---

## Multiple GCP Projects

### Option 1: One Project, Multiple Stacks

Same GCP project for all environments:

```bash
export GCP_PROJECT_ID=my-project
task pulumi:init-stack STACK=dev
task pulumi:init-stack STACK=staging
task pulumi:init-stack STACK=prod
```

Resources differentiated by prefix: `dev-bucket`, `staging-bucket`, etc.

### Option 2: Separate Projects (Recommended for Production)

Each environment in its own GCP project:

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

**State bucket can remain in one project** (the bootstrap project).

---

## Cleanup (Optional)

### Delete State Bucket

```bash
task cleanup:bucket
```

⚠️ **DANGER**: Deletes ALL Pulumi state. Only use to start from scratch.

### Delete KMS Key

```bash
task cleanup:kms
```

⚠️ **NOTE**: 30-day waiting period before permanent deletion.

---

## Command Reference

| Command | Description |
|---------|-------------|
| `task bootstrap` | Create bucket and KMS (once) |
| `task pulumi:login` | Login to GCS backend |
| `task pulumi:init-stack STACK=name` | Create new stack |
| `task pulumi:config` | Configure stack |
| `task pulumi:preview` | Preview changes |
| `task pulumi:up` | Deploy infrastructure |
| `task pulumi:destroy` | Destroy infrastructure |
| `task pulumi:output` | View outputs |
| `task pulumi:select STACK=name` | Switch stacks |
| `task pulumi:refresh` | Refresh state |

---

## Common Issues

### Error: "permission denied" accessing bucket

**Solution:**
```bash
gcloud auth application-default login
```

### Error: "failed to decrypt" using secrets

**Solution:**
```bash
# Grant KMS permissions
gcloud kms keys add-iam-policy-binding pulumi-encryption-key \
  --keyring=pulumi-secrets \
  --location=us-central1 \
  --member="user:$(gcloud config get-value account)" \
  --role="roles/cloudkms.cryptoKeyEncrypterDecrypter"
```

### Error: "stack not found"

**Solution:**
```bash
# Verify backend login
pulumi logout
task pulumi:login

# List available stacks
pulumi stack ls
```

### Error: "backend URL mismatch"

**Solution:**
```bash
pulumi logout
task pulumi:login
```

---

## Additional Resources

- [Pulumi GCP Backend](https://www.pulumi.com/docs/concepts/state/#google-cloud-storage)
- [Pulumi Secrets Management](https://www.pulumi.com/docs/concepts/secrets/)
- [GCP KMS Documentation](https://cloud.google.com/kms/docs)
- [Taskfile Documentation](https://taskfile.dev/)

---

## Summary

This setup provides:
- ✅ Centralized state in GCS
- ✅ Automatic versioning and backup
- ✅ Team collaboration
- ✅ Secure secret management with KMS
- ✅ No manual passphrase management
- ✅ Full audit trail via GCP
- ✅ Production-ready infrastructure

Start with `task init` and you're ready to go!
