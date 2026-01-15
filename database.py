"""Database components for the three-tier e-commerce application"""

import pulumi
from pulumi_gcp import sql, servicenetworking

def create_database(vpc, gcp_region, gcp_project):
    """Create Cloud SQL instance and database"""

    # Cloud SQL instance for database (using public IP for simplicity)
    db_instance = sql.DatabaseInstance('ecommerce-db',
        database_version='POSTGRES_13',
        settings=sql.DatabaseInstanceSettingsArgs(
            tier='db-f1-micro',
            disk_size=10,
            disk_type='PD_SSD',
            ip_configuration=sql.DatabaseInstanceSettingsIpConfigurationArgs(
                ipv4_enabled=True,  # Use public IP for simplicity
                authorized_networks=[]  # Allow all networks (for demo)
            ),
            backup_configuration=sql.DatabaseInstanceSettingsBackupConfigurationArgs(
                enabled=True,
                start_time='03:00'
            )
        ),
        region=gcp_region
    )

    # Create database
    database = sql.Database('ecommerce-database',
        instance=db_instance.name,
        name='ecommerce'
    )

    return {
        'db_instance': db_instance,
        'database': database
    }