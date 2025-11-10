"""
Google Cloud Storage resources
"""

import pulumi
import pulumi_gcp as gcp
from config import common_labels, project, region


def create_bucket(name: str, **kwargs) -> gcp.storage.Bucket:
    """
    Create a GCS bucket with standard configuration

    Args:
        name: Bucket name suffix (will be prefixed with project name)
        **kwargs: Additional arguments to pass to Bucket

    Returns:
        GCS Bucket resource
    """
    bucket_name = f"bucket-{project}-{name}"

    # Merge common labels with any provided labels
    labels = {**common_labels, **kwargs.pop("labels", {})}

    # Default configuration
    defaults = {
        "location": region,
        "force_destroy": True,  # Allow bucket deletion even if not empty (use carefully!)
        "uniform_bucket_level_access": True,
        "labels": labels,
    }

    # Merge defaults with provided kwargs
    bucket_config = {**defaults, **kwargs}

    bucket = gcp.storage.Bucket(bucket_name, **bucket_config)

    return bucket


# Create example bucket
example_bucket = create_bucket("example")

# Export storage outputs
pulumi.export("bucket_name", example_bucket.name)
pulumi.export("bucket_url", example_bucket.url)
