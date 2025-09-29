"""
API Routes for Manager Assistant Application
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from typing import List, Optional

from src.core.llm.providers import LLMProviderRegistry
from src.mcp_server.registry import ToolRegistry
from src.core.context.manager import ContextManager
from src.security.auth import get_current_user

# Security
security = HTTPBearer()

# Router
api_router = APIRouter()


class QueryRequest(BaseModel):
    """Request model for query processing."""
    query: str
    context_sources: Optional[List[str]] = None
    max_tokens: Optional[int] = None
    temperature: Optional[float] = None


class QueryResponse(BaseModel):
    """Response model for query processing."""
    answer: str
    sources: List[str]
    confidence: float
    processing_time: float
    tokens_used: int


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    version: str
    services: dict


@api_router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        version="0.1.0",
        services={
            "database": "connected",
            "redis": "connected",
            "llm_providers": "available"
        }
    )


@api_router.post("/query", response_model=QueryResponse)
async def process_query(
    request: QueryRequest,
    current_user: dict = Depends(get_current_user),
    llm_providers: LLMProviderRegistry = Depends(lambda: LLMProviderRegistry()),
    tool_registry: ToolRegistry = Depends(lambda: ToolRegistry()),
    context_manager: ContextManager = Depends(lambda: ContextManager())
):
    """Process a natural language query."""
    try:
        # Get available tools
        available_tools = await tool_registry.get_available_tools()
        
        # Get context from sources
        context = await context_manager.get_context(
            query=request.query,
            sources=request.context_sources or ["all"],
            max_tokens=request.max_tokens
        )
        
        # Process with LLM
        llm_provider = llm_providers.get_default_provider()
        response = await llm_provider.process_query(
            query=request.query,
            context=context,
            tools=available_tools,
            temperature=request.temperature
        )
        
        return QueryResponse(
            answer=response.answer,
            sources=response.sources,
            confidence=response.confidence,
            processing_time=response.processing_time,
            tokens_used=response.tokens_used
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Query processing failed: {str(e)}"
        )


@api_router.get("/tools")
async def list_tools(
    current_user: dict = Depends(get_current_user),
    tool_registry: ToolRegistry = Depends(lambda: ToolRegistry())
):
    """List available MCP tools."""
    tools = await tool_registry.get_available_tools()
    return {"tools": [tool.to_dict() for tool in tools]}


@api_router.get("/providers")
async def list_llm_providers(
    current_user: dict = Depends(get_current_user),
    llm_providers: LLMProviderRegistry = Depends(lambda: LLMProviderRegistry())
):
    """List available LLM providers."""
    providers = llm_providers.get_available_providers()
    return {"providers": providers}
