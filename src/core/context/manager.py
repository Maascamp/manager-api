"""
Context Management System for LLM Processing
"""
import asyncio
import hashlib
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass
from enum import Enum

import structlog
from opentelemetry import trace

logger = structlog.get_logger(__name__)
tracer = trace.get_tracer(__name__)


class ContextSource(str, Enum):
    """Available context sources."""
    GMAIL = "gmail"
    DRIVE = "drive"
    CALENDAR = "calendar"
    JIRA = "jira"
    CONFLUENCE = "confluence"
    SLACK = "slack"


@dataclass
class ContextItem:
    """Individual context item."""
    source: ContextSource
    content: str
    metadata: Dict[str, Any]
    relevance_score: float
    timestamp: float


@dataclass
class ContextResult:
    """Context processing result."""
    content: str
    sources: List[str]
    total_tokens: int
    processing_time: float
    items: List[ContextItem]


class ContextManager:
    """Manages context selection, summarization, and optimization."""
    
    def __init__(self, max_tokens: int = 32000):
        self.max_tokens = max_tokens
        self._cache: Dict[str, ContextResult] = {}
        self._summarization_cache: Dict[str, str] = {}
    
    async def get_context(
        self,
        query: str,
        sources: List[str] = None,
        max_tokens: Optional[int] = None
    ) -> ContextResult:
        """Get optimized context for a query."""
        with tracer.start_as_current_span("context.get_context") as span:
            span.set_attribute("query", query)
            span.set_attribute("sources", sources or ["all"])
            
            # Check cache first
            cache_key = self._get_cache_key(query, sources)
            if cache_key in self._cache:
                logger.info("Context cache hit", cache_key=cache_key)
                return self._cache[cache_key]
            
            # Get context from sources
            context_items = await self._fetch_context_items(query, sources or ["all"])
            
            # Optimize context for token limits
            optimized_context = await self._optimize_context(
                context_items,
                max_tokens or self.max_tokens
            )
            
            # Create result
            result = ContextResult(
                content=optimized_context.content,
                sources=optimized_context.sources,
                total_tokens=optimized_context.total_tokens,
                processing_time=optimized_context.processing_time,
                items=context_items
            )
            
            # Cache result
            self._cache[cache_key] = result
            
            span.set_attribute("total_tokens", result.total_tokens)
            span.set_attribute("processing_time", result.processing_time)
            
            return result
    
    async def _fetch_context_items(
        self,
        query: str,
        sources: List[str]
    ) -> List[ContextItem]:
        """Fetch context items from specified sources."""
        items = []
        
        # This would integrate with MCP tools
        # For now, return mock data
        if "all" in sources or "gmail" in sources:
            items.append(ContextItem(
                source=ContextSource.GMAIL,
                content="Recent emails about project updates",
                metadata={"count": 5, "date_range": "last_week"},
                relevance_score=0.8,
                timestamp=1234567890.0
            ))
        
        if "all" in sources or "jira" in sources:
            items.append(ContextItem(
                source=ContextSource.JIRA,
                content="Open issues and project status",
                metadata={"issue_count": 12, "priority": "high"},
                relevance_score=0.9,
                timestamp=1234567890.0
            ))
        
        return items
    
    async def _optimize_context(
        self,
        items: List[ContextItem],
        max_tokens: int
    ) -> ContextResult:
        """Optimize context to fit within token limits."""
        with tracer.start_as_current_span("context.optimize") as span:
            # Sort by relevance score
            sorted_items = sorted(items, key=lambda x: x.relevance_score, reverse=True)
            
            # Calculate token usage and select items
            selected_items = []
            total_tokens = 0
            
            for item in sorted_items:
                item_tokens = self._estimate_tokens(item.content)
                if total_tokens + item_tokens <= max_tokens:
                    selected_items.append(item)
                    total_tokens += item_tokens
                else:
                    # Try to summarize remaining items
                    remaining_items = sorted_items[len(selected_items):]
                    if remaining_items:
                        summary = await self._summarize_items(remaining_items)
                        if total_tokens + self._estimate_tokens(summary) <= max_tokens:
                            # Add summary as a new item
                            summary_item = ContextItem(
                                source=ContextSource.SLACK,  # Generic source for summaries
                                content=f"Summary: {summary}",
                                metadata={"type": "summary", "item_count": len(remaining_items)},
                                relevance_score=0.7,
                                timestamp=1234567890.0
                            )
                            selected_items.append(summary_item)
                            total_tokens += self._estimate_tokens(summary)
                    break
            
            # Combine content
            content_parts = []
            sources = []
            
            for item in selected_items:
                content_parts.append(f"[{item.source.value}] {item.content}")
                if item.source.value not in sources:
                    sources.append(item.source.value)
            
            content = "\n\n".join(content_parts)
            
            span.set_attribute("selected_items", len(selected_items))
            span.set_attribute("total_tokens", total_tokens)
            
            return ContextResult(
                content=content,
                sources=sources,
                total_tokens=total_tokens,
                processing_time=0.1,  # Mock processing time
                items=selected_items
            )
    
    async def _summarize_items(self, items: List[ContextItem]) -> str:
        """Summarize multiple context items."""
        if not items:
            return ""
        
        # Check cache
        cache_key = hashlib.md5(
            "|".join([item.content for item in items]).encode()
        ).hexdigest()
        
        if cache_key in self._summarization_cache:
            return self._summarization_cache[cache_key]
        
        # Create summary (simplified)
        summary = f"Summary of {len(items)} items from {', '.join(set(item.source.value for item in items))}"
        
        # Cache summary
        self._summarization_cache[cache_key] = summary
        
        return summary
    
    def _estimate_tokens(self, text: str) -> int:
        """Estimate token count for text."""
        # Simple estimation: ~4 characters per token
        return len(text) // 4
    
    def _get_cache_key(self, query: str, sources: List[str]) -> str:
        """Generate cache key for query and sources."""
        return hashlib.md5(
            f"{query}|{sorted(sources)}".encode()
        ).hexdigest()
    
    def clear_cache(self) -> None:
        """Clear context cache."""
        self._cache.clear()
        self._summarization_cache.clear()
        logger.info("Context cache cleared")
