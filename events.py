"""Event-driven components for decoupled e-commerce application"""

import pulumi
from pulumi_gcp import pubsub

def create_event_system():
    """Create Pub/Sub topics and subscriptions for event-driven architecture"""

    # Topic for order events
    order_topic = pubsub.Topic('order-events',
        name='order-events'
    )

    # Topic for user events
    user_topic = pubsub.Topic('user-events',
        name='user-events'
    )

    # Topic for inventory events
    inventory_topic = pubsub.Topic('inventory-events',
        name='inventory-events'
    )

    # Subscription for order processing (could be consumed by backend services)
    order_subscription = pubsub.Subscription('order-processing-sub',
        topic=order_topic.name,
        ack_deadline_seconds=60
    )

    # Subscription for user notifications
    user_subscription = pubsub.Subscription('user-notification-sub',
        topic=user_topic.name,
        ack_deadline_seconds=60
    )

    # Subscription for inventory updates
    inventory_subscription = pubsub.Subscription('inventory-update-sub',
        topic=inventory_topic.name,
        ack_deadline_seconds=60
    )

    return {
        'order_topic': order_topic,
        'user_topic': user_topic,
        'inventory_topic': inventory_topic,
        'order_subscription': order_subscription,
        'user_subscription': user_subscription,
        'inventory_subscription': inventory_subscription
    }