"""Load Balancer components for the three-tier e-commerce application"""

import pulumi
from pulumi_gcp import compute

def create_load_balancer(frontend_backend, api_backend):
    """Create URL map, HTTP proxy, and forwarding rule for load balancing"""

    # URL map
    url_map = compute.URLMap('ecommerce-url-map',
        default_service=frontend_backend.id,
        host_rules=[
            compute.URLMapHostRuleArgs(
                hosts=['*'],
                path_matcher='path-matcher'
            )
        ],
        path_matchers=[
            compute.URLMapPathMatcherArgs(
                name='path-matcher',
                default_service=frontend_backend.id,
                path_rules=[
                    compute.URLMapPathMatcherPathRuleArgs(
                        paths=['/api/*'],
                        service=api_backend.id
                    )
                ]
            )
        ]
    )

    # HTTP proxy
    http_proxy = compute.TargetHttpProxy('ecommerce-http-proxy',
        url_map=url_map.id
    )

    # Forwarding rule (load balancer)
    forwarding_rule = compute.GlobalForwardingRule('ecommerce-forwarding-rule',
        target=http_proxy.id,
        port_range='80',
        ip_protocol='TCP'
    )

    return {
        'url_map': url_map,
        'http_proxy': http_proxy,
        'forwarding_rule': forwarding_rule
    }