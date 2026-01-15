"""Main orchestration file for the three-tier e-commerce application"""

import pulumi
from networking import create_networking
from database import create_database
from storage import create_storage
from iam import create_iam
from frontend import create_frontend
from backend import create_backend
from load_balancer import create_load_balancer
from events import create_event_system
from pulumi_gcp import serviceaccount

# Get the GCP project and region from config
config = pulumi.Config()
gcp_project = config.get('gcp:project')
gcp_region = config.get('gcp:region') or 'us-central1'

# Create networking components (VPC, subnets, firewalls, VPC connector)
networking = create_networking(gcp_region)
vpc = networking['vpc']
# vpc_connector = networking['vpc_connector']  # Commented out

# Create IAM components (service accounts and permissions)
# Temporarily create a simple service account
cloud_run_sa = serviceaccount.Account('cloud-run-service-account',
    account_id='cloud-run-sa',
    display_name='Cloud Run Service Account'
)

# Create database components (Cloud SQL)
database_components = create_database(vpc, gcp_region, gcp_project)
db_instance = database_components['db_instance']
database = database_components['database']

# Create storage components (Cloud Storage)
storage_components = create_storage(gcp_region)
static_bucket = storage_components['static_bucket']

# Create event-driven components (Pub/Sub for decoupling)
event_system = create_event_system()

# Create frontend components (Web Tier)
frontend_components = create_frontend(gcp_region, cloud_run_sa, static_bucket)
frontend_service = frontend_components['frontend_service']
frontend_backend = frontend_components['frontend_backend']

# Create backend components (Application Tier)
backend_components = create_backend(gcp_region, cloud_run_sa, db_instance, database)
api_service = backend_components['api_service']
api_backend = backend_components['api_backend']

# Create load balancer components
lb_components = create_load_balancer(frontend_backend, api_backend)
forwarding_rule = lb_components['forwarding_rule']

# Export important outputs
pulumi.export('vpc_name', vpc.name)
pulumi.export('db_instance_name', db_instance.name)
pulumi.export('db_private_ip', db_instance.private_ip_address)
pulumi.export('frontend_service_url', frontend_service.statuses[0].url)
pulumi.export('api_service_url', api_service.statuses[0].url)
pulumi.export('static_bucket_name', static_bucket.name)
pulumi.export('load_balancer_ip', forwarding_rule.ip_address)

# Export event system topics
pulumi.export('order_topic_name', event_system['order_topic'].name)
pulumi.export('user_topic_name', event_system['user_topic'].name)
pulumi.export('inventory_topic_name', event_system['inventory_topic'].name)
