"""Networking components for the three-tier e-commerce application"""

import pulumi
from pulumi_gcp import compute, vpcaccess

def create_networking(gcp_region):
    """Create VPC, subnets, firewalls, and VPC connector"""

    # Create a VPC network
    vpc = compute.Network('ecommerce-vpc',
        auto_create_subnetworks=False,
        description='VPC for three-tier e-commerce application'
    )

    # Create subnets for different tiers
    web_subnet = compute.Subnetwork('web-subnet',
        network=vpc.id,
        ip_cidr_range='10.0.1.0/24',
        region=gcp_region,
        description='Subnet for web tier'
    )

    app_subnet = compute.Subnetwork('app-subnet',
        network=vpc.id,
        ip_cidr_range='10.0.2.0/24',
        region=gcp_region,
        description='Subnet for application tier'
    )

    data_subnet = compute.Subnetwork('data-subnet',
        network=vpc.id,
        ip_cidr_range='10.0.3.0/24',
        region=gcp_region,
        description='Subnet for data tier'
    )

    # Firewall rules
    web_firewall = compute.Firewall('web-firewall',
        network=vpc.id,
        allows=[
            compute.FirewallAllowArgs(
                protocol='tcp',
                ports=['80', '443']
            )
        ],
        source_ranges=['0.0.0.0/0'],
        target_tags=['web']
    )

    app_firewall = compute.Firewall('app-firewall',
        network=vpc.id,
        allows=[
            compute.FirewallAllowArgs(
                protocol='tcp',
                ports=['8080']
            )
        ],
        source_ranges=['10.0.1.0/24'],  # Only from web subnet
        target_tags=['app']
    )

    # VPC connector for Cloud Run to access Cloud SQL (commented out for public IP setup)
    # vpc_connector = vpcaccess.Connector('vpc-connector',
    #     network=vpc.id,
    #     ip_cidr_range='10.8.0.0/28',
    #     region=gcp_region,
    #     min_instances=2  # Minimum instances required
    # )

    return {
        'vpc': vpc,
        'web_subnet': web_subnet,
        'app_subnet': app_subnet,
        'data_subnet': data_subnet,
        'web_firewall': web_firewall,
        'app_firewall': app_firewall,
        # 'vpc_connector': vpc_connector
    }