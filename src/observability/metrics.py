"""
OpenTelemetry Metrics Configuration
"""
import os
from opentelemetry import metrics
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.exporter.prometheus import PrometheusExporter
from opentelemetry.sdk.resources import Resource

import structlog

logger = structlog.get_logger(__name__)


def setup_metrics() -> None:
    """Setup OpenTelemetry metrics."""
    # Create resource
    resource = Resource.create({
        "service.name": os.getenv("OTEL_SERVICE_NAME", "manager-assistant"),
        "service.version": "0.1.0",
        "deployment.environment": os.getenv("ENVIRONMENT", "development")
    })
    
    # Create meter provider
    meter_provider = MeterProvider(resource=resource)
    metrics.set_meter_provider(meter_provider)
    
    # Setup Prometheus exporter
    prometheus_endpoint = os.getenv("OTEL_EXPORTER_PROMETHEUS_ENDPOINT")
    if prometheus_endpoint:
        prometheus_exporter = PrometheusExporter()
        metric_reader = PeriodicExportingMetricReader(
            prometheus_exporter,
            export_interval_millis=5000
        )
        meter_provider.add_metric_reader(metric_reader)
        logger.info("Prometheus metrics configured", endpoint=prometheus_endpoint)
    
    logger.info("OpenTelemetry metrics initialized")


def get_meter(name: str) -> metrics.Meter:
    """Get a meter instance."""
    return metrics.get_meter(name)
