"""
Manager Assistant Application - Main Entry Point
"""
import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

from src.api.routes import api_router
from src.core.llm.providers import LLMProviderRegistry
from src.mcp_server.registry import ToolRegistry
from src.observability.tracing import setup_tracing
from src.observability.metrics import setup_metrics
from src.observability.logging import setup_logging
from src.security.credential_manager import CredentialManager
from src.core.context.manager import ContextManager


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan manager for startup and shutdown events."""
    # Startup
    setup_logging()
    setup_tracing()
    setup_metrics()
    
    # Initialize core components
    app.state.credential_manager = CredentialManager()
    app.state.tool_registry = ToolRegistry()
    app.state.context_manager = ContextManager()
    app.state.llm_providers = LLMProviderRegistry()
    
    # Initialize tools
    await app.state.tool_registry.initialize_tools()
    
    yield
    
    # Shutdown
    await app.state.tool_registry.cleanup()


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="Manager Assistant API",
        description="Intelligent assistant for organizational data querying",
        version="0.1.0",
        lifespan=lifespan,
    )
    
    # Security middleware
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=["localhost", "127.0.0.1", "*.local"]
    )
    
    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include API routes
    app.include_router(api_router, prefix="/api/v1")
    
    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
