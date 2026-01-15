# GCP Full Three-Tier E-Commerce Application

This Pulumi project deploys a complete three-tier e-commerce application architecture on Google Cloud Platform (GCP). It includes VPC networking, subnets, load balancers, Cloud Run services, Cloud SQL database, and event-driven Pub/Sub messaging for decoupling.

## Architecture Overview

### Three Tiers:
1. **Web Tier (Presentation)**: Cloud Run service for frontend, served via Load Balancer
2. **Application Tier (Business Logic)**: Cloud Run service for API/backend with event processing
3. **Data Tier**: Cloud SQL PostgreSQL database

### Networking:
- Custom VPC with dedicated subnets for web, application, and data tiers
- Firewall rules for secure communication between tiers

### Event-Driven Decoupling:
- **Pub/Sub Topics**: `order-events`, `user-events`, `inventory-events`
- **Subscriptions**: For processing events asynchronously
- Services can publish events and subscribe to relevant topics for loose coupling

## Project Structure

The code is organized into separate modules for clarity:

- `__main__.py`: Main orchestration file that imports and coordinates all components
- `networking.py`: VPC, subnets, firewalls, and VPC connector
- `database.py`: Cloud SQL instance and database creation
- `storage.py`: Cloud Storage bucket for static assets
- `iam.py`: Service accounts and IAM permissions
- `frontend.py`: Web tier Cloud Run service and load balancer components
- `backend.py`: Application tier Cloud Run service and load balancer components
- `load_balancer.py`: URL mapping, HTTP proxy, and forwarding rules
- `events.py`: Pub/Sub topics and subscriptions for event-driven architecture

## Key Features

- **Modular Architecture**: Each tier and component is in its own file for easy understanding
- **Event-Driven**: Pub/Sub enables asynchronous communication between services
- **Decoupled Services**: Frontend and backend communicate via events and API calls
- **Security**: Private database access, VPC isolation, minimal IAM permissions
- **Scalability**: Cloud Run auto-scaling, load balancer distribution

## Component Relationships

```
Frontend Service ──┬─→ Load Balancer ←─┬─→ API Service
                   │                   │
                   └─→ Pub/Sub Topics ←┼─→ Event Subscriptions
                                       │
                                       └─→ Cloud Functions (future event processors)
                                       │
Cloud Storage ←────────────────────────┼─→ Cloud SQL Database
                                       │
VPC Network ←──────────────────────────┴─→ VPC Connector
```

## Prerequisites

1. **Google Cloud SDK**: Install and configure `gcloud`
2. **Pulumi CLI**: Install Pulumi
3. **GCP Project**: Create or select a GCP project
4. **Enable APIs**: Enable required APIs in GCP Console:
   - Compute Engine API
   - Cloud Run API
   - Cloud SQL Admin API
   - Cloud Storage API
   - VPC Access API
   - Cloud Pub/Sub API

## Setup

1. **Authenticate**:
   ```bash
   gcloud auth login
   gcloud config set project YOUR_PROJECT_ID
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Pulumi**:
   ```bash
   pulumi config set gcp:project YOUR_PROJECT_ID
   pulumi config set gcp:region us-central1  # or your preferred region
   ```

## Deployment

1. **Preview the deployment**:
   ```bash
   pulumi preview
   ```

2. **Deploy**:
   ```bash
   pulumi up
   ```

## Event-Driven Architecture

### Current Implementation:
- **Synchronous**: Frontend calls API directly via load balancer
- **Asynchronous**: Services can publish/subscribe to Pub/Sub topics

### Event Flow Example:
1. User places order → Frontend publishes to `order-events` topic
2. Backend service subscribes to `order-events` for processing
3. Inventory service subscribes to `order-events` to update stock
4. Notification service subscribes to `user-events` for emails

### Future Enhancements:
- Add Cloud Functions to process events
- Implement event sourcing patterns
- Add dead letter queues for failed events

## Resources Created

- **Networking**: VPC, 3 subnets, firewalls, VPC connector
- **Database**: Cloud SQL PostgreSQL instance with private IP
- **Compute**: 2 Cloud Run services (frontend + API)
- **Storage**: Cloud Storage bucket for static assets
- **Load Balancing**: HTTP load balancer with URL routing
- **Messaging**: 3 Pub/Sub topics with subscriptions
- **IAM**: Service accounts with minimal permissions

## Outputs

After deployment, Pulumi will output:
- VPC and subnet information
- Database connection details
- Service URLs and load balancer IP
- Pub/Sub topic names

## Customization

### Container Images
Replace placeholder images (`gcr.io/cloudrun/hello`) with your applications:

1. Build and push your frontend:
   ```bash
   gcloud builds submit --tag gcr.io/YOUR_PROJECT/frontend .
   ```

2. Update the image in `frontend.py`

3. Do the same for the API service in `backend.py`

### Event Processing
To make it fully event-driven, add Cloud Functions that subscribe to the topics:

```python
# Example Cloud Function for order processing
@functions_framework.cloud_event
def process_order(cloud_event):
    # Process order event
    pass
```

### Database Schema
The Cloud SQL instance is ready. Add your e-commerce schema (users, products, orders, etc.).

## Security Notes

- Database uses private IP within VPC
- Firewall rules restrict access
- Service accounts have minimal required permissions
- Static bucket is publicly readable for web assets

## Learning Focus

This setup demonstrates:
- **Infrastructure as Code** with Pulumi
- **Microservices Architecture** with separate tiers
- **Event-Driven Design** with Pub/Sub
- **GCP Networking** (VPC, subnets, load balancing)
- **Serverless Computing** (Cloud Run)
- **Managed Databases** (Cloud SQL)
- **Message Queues** (Pub/Sub)

Each file focuses on a specific aspect, making it easy to understand how components relate and can be modified independently.