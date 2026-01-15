"""IAM components for the three-tier e-commerce application"""

import pulumi
from pulumi_gcp import serviceaccount, projects

def create_iam(gcp_project):
    """Create service accounts and IAM permissions"""

    # Create a service account for Cloud Run
    cloud_run_sa = serviceaccount.Account('cloud-run-service-account',
        account_id='cloud-run-sa',
        display_name='Cloud Run Service Account'
    )

    # Grant necessary permissions for Cloud SQL access
    cloud_run_iam = projects.iam_member.IAMMember('cloud-run-iam',
        project=gcp_project,
        role='roles/cloudsql.client',
        member=pulumi.Output.concat('serviceAccount:', cloud_run_sa.email)
    )

    return {
        'cloud_run_sa': cloud_run_sa,
        'cloud_run_iam': cloud_run_iam
    }