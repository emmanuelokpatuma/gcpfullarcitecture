"""Backend (Application Tier) components for the three-tier e-commerce application"""

import pulumi
from pulumi_gcp import cloudrun, compute

def create_backend(gcp_region, cloud_run_sa, db_instance, database):
    """Create Cloud Run API service and load balancer components"""

    # Cloud Run service for API (application tier)
    api_service = cloudrun.Service('api-service',
        location=gcp_region,
        template=cloudrun.ServiceTemplateArgs(
            spec=cloudrun.ServiceTemplateSpecArgs(
                containers=[
                    cloudrun.ServiceTemplateSpecContainerArgs(
                        image='gcr.io/cloudrun/hello',  # Placeholder image
                        ports=[
                            cloudrun.ServiceTemplateSpecContainerPortArgs(
                                container_port=8080
                            )
                        ],
                        envs=[
                            cloudrun.ServiceTemplateSpecContainerEnvArgs(
                                name='DB_HOST',
                                value=db_instance.private_ip_address
                            ),
                            cloudrun.ServiceTemplateSpecContainerEnvArgs(
                                name='DB_NAME',
                                value=database.name
                            )
                        ]
                    )
                ],
                service_account_name=cloud_run_sa.email
            ),
            metadata=cloudrun.ServiceTemplateMetadataArgs(
                annotations={
                    # Removed VPC connector for public IP database access
                }
            )
        ),
        traffics=[
            cloudrun.ServiceTrafficArgs(
                percent=100,
                latest_revision=True
            )
        ]
    )

    # Serverless NEG for API
    api_neg = compute.RegionNetworkEndpointGroup('api-neg',
        network_endpoint_type='SERVERLESS',
        region=gcp_region,
        cloud_run=compute.RegionNetworkEndpointGroupCloudRunArgs(
            service=api_service.name
        )
    )

    # Backend service for API
    api_backend = compute.BackendService('api-backend',
        backends=[
            compute.BackendServiceBackendArgs(
                group=api_neg.id
            )
        ],
        protocol='HTTP',
        load_balancing_scheme='EXTERNAL'
    )

    return {
        'api_service': api_service,
        'api_neg': api_neg,
        'api_backend': api_backend
    }