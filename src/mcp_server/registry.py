"""
MCP Tool Registry for managing available tools
"""
import asyncio
from typing import Dict, List, Optional, Any
from abc import ABC, abstractmethod
from dataclasses import dataclass

import structlog
from opentelemetry import trace

logger = structlog.get_logger(__name__)
tracer = trace.get_tracer(__name__)


@dataclass
class ToolMetadata:
    """Metadata for MCP tools."""
    name: str
    description: str
    version: str
    capabilities: List[str]
    authentication_required: bool
    rate_limit: Optional[int] = None


class BaseMCPTool(ABC):
    """Base class for MCP tools."""
    
    def __init__(self, credentials: Dict[str, Any]):
        self.credentials = credentials
        self._client = None
    
    @abstractmethod
    async def initialize(self) -> None:
        """Initialize the tool with credentials."""
        pass
    
    @abstractmethod
    async def search(self, query: str, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Search for data using the tool."""
        pass
    
    @abstractmethod
    async def get_details(self, item_id: str) -> Dict[str, Any]:
        """Get detailed information about a specific item."""
        pass
    
    @abstractmethod
    def get_metadata(self) -> ToolMetadata:
        """Get tool metadata."""
        pass
    
    async def cleanup(self) -> None:
        """Cleanup resources."""
        pass
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert tool to dictionary representation."""
        metadata = self.get_metadata()
        return {
            "name": metadata.name,
            "description": metadata.description,
            "version": metadata.version,
            "capabilities": metadata.capabilities,
            "authentication_required": metadata.authentication_required,
            "rate_limit": metadata.rate_limit
        }


class ToolRegistry:
    """Registry for managing MCP tools."""
    
    def __init__(self):
        self._tools: Dict[str, BaseMCPTool] = {}
        self._initialized = False
    
    async def initialize_tools(self) -> None:
        """Initialize all registered tools."""
        if self._initialized:
            return
        
        with tracer.start_as_current_span("tools.initialize") as span:
            initialization_tasks = []
            
            for name, tool in self._tools.items():
                task = asyncio.create_task(self._initialize_tool(name, tool))
                initialization_tasks.append(task)
            
            await asyncio.gather(*initialization_tasks, return_exceptions=True)
            self._initialized = True
            
            span.set_attribute("tools_initialized", len(self._tools))
            logger.info("Tools initialized", tool_count=len(self._tools))
    
    async def _initialize_tool(self, name: str, tool: BaseMCPTool) -> None:
        """Initialize a single tool."""
        try:
            await tool.initialize()
            logger.info("Tool initialized", tool_name=name)
        except Exception as e:
            logger.error("Tool initialization failed", tool_name=name, error=str(e))
    
    def register_tool(self, name: str, tool: BaseMCPTool) -> None:
        """Register a new tool."""
        self._tools[name] = tool
        logger.info("Tool registered", tool_name=name)
    
    async def get_available_tools(self) -> List[BaseMCPTool]:
        """Get list of available tools."""
        if not self._initialized:
            await self.initialize_tools()
        return list(self._tools.values())
    
    async def get_tool(self, name: str) -> Optional[BaseMCPTool]:
        """Get a specific tool by name."""
        return self._tools.get(name)
    
    async def execute_tool(
        self,
        tool_name: str,
        operation: str,
        parameters: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute a tool operation."""
        tool = await self.get_tool(tool_name)
        if not tool:
            raise ValueError(f"Tool '{tool_name}' not found")
        
        with tracer.start_as_current_span("tool.execute") as span:
            span.set_attribute("tool_name", tool_name)
            span.set_attribute("operation", operation)
            
            try:
                if operation == "search":
                    result = await tool.search(
                        query=parameters.get("query", ""),
                        filters=parameters.get("filters")
                    )
                elif operation == "get_details":
                    result = await tool.get_details(
                        item_id=parameters.get("item_id", "")
                    )
                else:
                    raise ValueError(f"Unknown operation: {operation}")
                
                span.set_attribute("success", True)
                return {"success": True, "data": result}
                
            except Exception as e:
                span.set_attribute("success", False)
                span.set_attribute("error", str(e))
                logger.error("Tool execution failed", tool_name=tool_name, error=str(e))
                return {"success": False, "error": str(e)}
    
    async def cleanup(self) -> None:
        """Cleanup all tools."""
        cleanup_tasks = []
        
        for name, tool in self._tools.items():
            task = asyncio.create_task(tool.cleanup())
            cleanup_tasks.append(task)
        
        await asyncio.gather(*cleanup_tasks, return_exceptions=True)
        logger.info("Tools cleanup completed")
    
    def get_tool_metadata(self) -> List[Dict[str, Any]]:
        """Get metadata for all tools."""
        return [tool.to_dict() for tool in self._tools.values()]
