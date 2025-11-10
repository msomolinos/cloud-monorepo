"""
Shared configuration for GCP infrastructure
"""

import pulumi

# Get configuration values
config = pulumi.Config()
gcp_config = pulumi.Config("gcp")

# GCP Settings
project = gcp_config.require("project")
region = gcp_config.get("region") or "us-central1"
stack = pulumi.get_stack()

# Common labels to apply to all resources
common_labels = {
    "environment": stack,
    "managed-by": "pulumi",
}
