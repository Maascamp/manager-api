"""
Structured Logging Configuration with OpenTelemetry Correlation
"""
import os
import sys
from typing import Any, Dict

import structlog
from opentelemetry import trace
from opentelemetry.instrumentation.logging import LoggingInstrumentor


def setup_logging() -> None:
    """Setup structured logging with OpenTelemetry correlation."""
    # Configure structlog
    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.JSONRenderer()
        ],
        wrapper_class=structlog.make_filtering_bound_logger(
            os.getenv("OTEL_LOG_LEVEL", "INFO")
        ),
        logger_factory=structlog.WriteLoggerFactory(file=sys.stdout),
        cache_logger_on_first_use=True,
    )
    
    # Setup OpenTelemetry logging instrumentation
    LoggingInstrumentor().instrument()
    
    logger = structlog.get_logger(__name__)
    logger.info("Structured logging initialized")


def get_logger(name: str) -> structlog.BoundLogger:
    """Get a structured logger instance."""
    return structlog.get_logger(name)


def log_with_trace(logger: structlog.BoundLogger, message: str, **kwargs: Any) -> None:
    """Log message with current trace context."""
    current_span = trace.get_current_span()
    if current_span and current_span.is_recording():
        span_context = current_span.get_span_context()
        logger.info(
            message,
            trace_id=format(span_context.trace_id, '032x'),
            span_id=format(span_context.span_id, '016x'),
            **kwargs
        )
    else:
        logger.info(message, **kwargs)
