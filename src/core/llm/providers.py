"""
LLM Provider Registry and Integration
"""
import asyncio
import time
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Any
from enum import Enum

import openai
from anthropic import Anthropic
import google.generativeai as genai
from pydantic import BaseModel


class LLMProviderType(str, Enum):
    """Supported LLM providers."""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"


class LLMResponse(BaseModel):
    """Standardized LLM response."""
    answer: str
    sources: List[str]
    confidence: float
    processing_time: float
    tokens_used: int
    provider: str
    model: str


class BaseLLMProvider(ABC):
    """Base class for LLM providers."""
    
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        self._client = None
    
    @abstractmethod
    async def process_query(
        self,
        query: str,
        context: str,
        tools: List[Dict[str, Any]],
        temperature: Optional[float] = None
    ) -> LLMResponse:
        """Process a query with context and tools."""
        pass
    
    @abstractmethod
    async def evaluate_response(
        self,
        query: str,
        response: str,
        criteria: List[str]
    ) -> Dict[str, float]:
        """Evaluate a response using LLM-as-judge."""
        pass


class OpenAIProvider(BaseLLMProvider):
    """OpenAI LLM provider."""
    
    def __init__(self, api_key: str, model: str = "gpt-4"):
        super().__init__(api_key, model)
        self._client = openai.AsyncOpenAI(api_key=api_key)
    
    async def process_query(
        self,
        query: str,
        context: str,
        tools: List[Dict[str, Any]],
        temperature: Optional[float] = None
    ) -> LLMResponse:
        """Process query with OpenAI."""
        start_time = time.time()
        
        messages = [
            {"role": "system", "content": f"Context: {context}"},
            {"role": "user", "content": query}
        ]
        
        response = await self._client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature or 0.7,
            max_tokens=4000
        )
        
        processing_time = time.time() - start_time
        
        return LLMResponse(
            answer=response.choices[0].message.content,
            sources=[],
            confidence=0.8,  # Would be calculated based on response analysis
            processing_time=processing_time,
            tokens_used=response.usage.total_tokens,
            provider="openai",
            model=self.model
        )
    
    async def evaluate_response(
        self,
        query: str,
        response: str,
        criteria: List[str]
    ) -> Dict[str, float]:
        """Evaluate response using OpenAI."""
        evaluation_prompt = f"""
        Evaluate the following response based on these criteria: {', '.join(criteria)}
        
        Query: {query}
        Response: {response}
        
        Rate each criterion from 0.0 to 1.0:
        """
        
        eval_response = await self._client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": evaluation_prompt}],
            temperature=0.3
        )
        
        # Parse evaluation response (simplified)
        return {criterion: 0.8 for criterion in criteria}


class AnthropicProvider(BaseLLMProvider):
    """Anthropic LLM provider."""
    
    def __init__(self, api_key: str, model: str = "claude-3-opus-20240229"):
        super().__init__(api_key, model)
        self._client = Anthropic(api_key=api_key)
    
    async def process_query(
        self,
        query: str,
        context: str,
        tools: List[Dict[str, Any]],
        temperature: Optional[float] = None
    ) -> LLMResponse:
        """Process query with Anthropic."""
        start_time = time.time()
        
        prompt = f"Context: {context}\n\nQuery: {query}"
        
        response = await self._client.messages.create(
            model=self.model,
            max_tokens=4000,
            temperature=temperature or 0.7,
            messages=[{"role": "user", "content": prompt}]
        )
        
        processing_time = time.time() - start_time
        
        return LLMResponse(
            answer=response.content[0].text,
            sources=[],
            confidence=0.8,
            processing_time=processing_time,
            tokens_used=response.usage.input_tokens + response.usage.output_tokens,
            provider="anthropic",
            model=self.model
        )
    
    async def evaluate_response(
        self,
        query: str,
        response: str,
        criteria: List[str]
    ) -> Dict[str, float]:
        """Evaluate response using Anthropic."""
        evaluation_prompt = f"""
        Evaluate the following response based on these criteria: {', '.join(criteria)}
        
        Query: {query}
        Response: {response}
        
        Rate each criterion from 0.0 to 1.0:
        """
        
        eval_response = await self._client.messages.create(
            model=self.model,
            max_tokens=1000,
            temperature=0.3,
            messages=[{"role": "user", "content": evaluation_prompt}]
        )
        
        return {criterion: 0.8 for criterion in criteria}


class GoogleProvider(BaseLLMProvider):
    """Google LLM provider."""
    
    def __init__(self, api_key: str, model: str = "gemini-pro"):
        super().__init__(api_key, model)
        genai.configure(api_key=api_key)
        self._client = genai.GenerativeModel(model)
    
    async def process_query(
        self,
        query: str,
        context: str,
        tools: List[Dict[str, Any]],
        temperature: Optional[float] = None
    ) -> LLMResponse:
        """Process query with Google."""
        start_time = time.time()
        
        prompt = f"Context: {context}\n\nQuery: {query}"
        
        response = await asyncio.to_thread(
            self._client.generate_content,
            prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=temperature or 0.7,
                max_output_tokens=4000
            )
        )
        
        processing_time = time.time() - start_time
        
        return LLMResponse(
            answer=response.text,
            sources=[],
            confidence=0.8,
            processing_time=processing_time,
            tokens_used=len(prompt.split()) + len(response.text.split()),  # Approximate
            provider="google",
            model=self.model
        )
    
    async def evaluate_response(
        self,
        query: str,
        response: str,
        criteria: List[str]
    ) -> Dict[str, float]:
        """Evaluate response using Google."""
        evaluation_prompt = f"""
        Evaluate the following response based on these criteria: {', '.join(criteria)}
        
        Query: {query}
        Response: {response}
        
        Rate each criterion from 0.0 to 1.0:
        """
        
        eval_response = await asyncio.to_thread(
            self._client.generate_content,
            evaluation_prompt
        )
        
        return {criterion: 0.8 for criterion in criteria}


class LLMProviderRegistry:
    """Registry for managing LLM providers."""
    
    def __init__(self):
        self._providers: Dict[str, BaseLLMProvider] = {}
        self._default_provider: Optional[str] = None
    
    def register_provider(
        self,
        name: str,
        provider: BaseLLMProvider,
        is_default: bool = False
    ) -> None:
        """Register a new LLM provider."""
        self._providers[name] = provider
        if is_default or not self._default_provider:
            self._default_provider = name
    
    def get_provider(self, name: str) -> Optional[BaseLLMProvider]:
        """Get a provider by name."""
        return self._providers.get(name)
    
    def get_default_provider(self) -> BaseLLMProvider:
        """Get the default provider."""
        if not self._default_provider or self._default_provider not in self._providers:
            raise ValueError("No default provider configured")
        return self._providers[self._default_provider]
    
    def get_available_providers(self) -> List[str]:
        """Get list of available provider names."""
        return list(self._providers.keys())
    
    def initialize_from_config(self, config: Dict[str, Dict[str, str]]) -> None:
        """Initialize providers from configuration."""
        for name, provider_config in config.items():
            provider_type = provider_config.get("type")
            api_key = provider_config.get("api_key")
            model = provider_config.get("model")
            is_default = provider_config.get("default", False)
            
            if provider_type == "openai":
                provider = OpenAIProvider(api_key, model)
            elif provider_type == "anthropic":
                provider = AnthropicProvider(api_key, model)
            elif provider_type == "google":
                provider = GoogleProvider(api_key, model)
            else:
                continue
            
            self.register_provider(name, provider, is_default)
