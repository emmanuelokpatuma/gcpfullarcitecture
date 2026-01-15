"""Storage components for the three-tier e-commerce application"""

import pulumi
from pulumi_gcp import storage

def create_storage(gcp_region):
    """Create Cloud Storage bucket for static assets"""

    # Cloud Storage bucket for static assets
    static_bucket = storage.Bucket('ecommerce-static',
        location=gcp_region,
        website=storage.BucketWebsiteArgs(
            main_page_suffix='index.html',
            not_found_page='404.html'
        )
    )

    # Make static bucket publicly readable
    static_bucket_iam = storage.BucketIAMBinding('static-bucket-iam',
        bucket=static_bucket.name,
        role='roles/storage.objectViewer',
        members=['allUsers']
    )

    return {
        'static_bucket': static_bucket,
        'static_bucket_iam': static_bucket_iam
    }