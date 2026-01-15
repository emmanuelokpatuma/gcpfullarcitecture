"""Frontend (Web Tier) components for the three-tier e-commerce application"""

import pulumi
from pulumi_gcp import run, compute

def create_frontend(gcp_region, cloud_run_sa, static_bucket):
    """Create Cloud Run frontend service and load balancer components"""

    # Cloud Run service for frontend (web tier)
    frontend_service = run.Service('frontend-service',
        location=gcp_region,
        template=run.ServiceTemplateArgs(
            spec=run.ServiceSpecArgs(
                containers=[
                    run.ServiceSpecTemplateSpecContainerArgs(
                        image='gcr.io/cloudrun/hello',  # Placeholder image
                        ports=[
                            run.ServiceSpecTemplateSpecContainerPortArgs(
                                container_port=8080
                            )
                        ],
                        env=[
                            run.ServiceSpecTemplateSpecContainerEnvArgs(
                                name='STATIC_BUCKET',
                                value=static_bucket.name
                            )
                        ]
                    )
                ],
                service_account_name=cloud_run_sa.email
            )
        ),
        traffics=[
            run.ServiceTrafficArgs(
                percent=100,
                latest_revision=True
            )
        ]
    )

    # Serverless NEG for frontend
    frontend_neg = compute.RegionNetworkEndpointGroup('frontend-neg',
        network_endpoint_type='SERVERLESS',
        region=gcp_region,
        cloud_run=compute.RegionNetworkEndpointGroupCloudRunArgs(
            service=frontend_service.name
        )
    )

    # Backend service for frontend
    frontend_backend = compute.BackendService('frontend-backend',
        backends=[
            compute.BackendServiceBackendArgs(
                group=frontend_neg.id
            )
        ],
        protocol='HTTP',
        load_balancing_scheme='EXTERNAL'
    )

    return {
        'frontend_service': frontend_service,
        'frontend_neg': frontend_neg,
        'frontend_backend': frontend_backend
    }