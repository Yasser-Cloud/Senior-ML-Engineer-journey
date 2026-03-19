"""
RAG Generator Module

TODO: Implement LLM-based generation for RAG

Learning objectives:
1. Create prompts with retrieved context
2. Call LLM API or local model
3. Handle streaming responses
4. Implement citation/source tracking

Reference: LLM Twin Course Lessons 1-3
"""

from typing import List, Optional, Generator
from dataclasses import dataclass


@dataclass
class GenerationResult:
    """Container for generation results"""
    answer: str
    sources: List[dict]
    metadata: dict


class PromptBuilder:
    """
    TODO: Implement prompt construction for RAG
    
    Consider:
    - System prompt for behavior
    - Context formatting
    - Question placement
    - Citation instructions
    """
    
    def __init__(self, system_prompt: str = None):
        """
        TODO: Initialize prompt builder
        
        Args:
            system_prompt: Optional custom system prompt
        """
        self.system_prompt = system_prompt or self._default_system_prompt()
    
    def _default_system_prompt(self) -> str:
        """
        TODO: Define default system prompt
        
        Should instruct the LLM to:
        - Answer based only on provided context
        - Cite sources
        - Admit when information is not available
        """
        raise NotImplementedError("Define default system prompt")
    
    def build_prompt(
        self,
        query: str,
        contexts: List[dict],
        max_context_length: int = 4000
    ) -> str:
        """
        TODO: Build the final prompt
        
        Steps:
        1. Format contexts with citations
        2. Add query
        3. Ensure within token limits
        
        Args:
            query: User question
            contexts: Retrieved documents
            max_context_length: Maximum context tokens
            
        Returns:
            Formatted prompt string
        """
        raise NotImplementedError("Implement prompt building")


class Generator:
    """
    TODO: Implement LLM generator
    
    Support multiple providers:
    - OpenAI
    - Anthropic
    - Local models (vLLM, Ollama)
    """
    
    def __init__(
        self,
        provider: str = "openai",
        model: str = "gpt-3.5-turbo",
        temperature: float = 0.7,
        **kwargs
    ):
        """
        TODO: Initialize generator
        
        Args:
            provider: LLM provider
            model: Model name
            temperature: Generation temperature
        """
        raise NotImplementedError("Initialize generator")
    
    def generate(
        self,
        prompt: str,
        max_tokens: int = 1024
    ) -> str:
        """
        TODO: Generate response
        
        Args:
            prompt: The full prompt
            max_tokens: Maximum tokens to generate
            
        Returns:
            Generated text
        """
        raise NotImplementedError("Implement generation")
    
    def generate_stream(
        self,
        prompt: str,
        max_tokens: int = 1024
    ) -> Generator[str, None, None]:
        """
        TODO: Stream response tokens
        
        Args:
            prompt: The full prompt
            max_tokens: Maximum tokens to generate
            
        Yields:
            Token strings
        """
        raise NotImplementedError("Implement streaming generation")


class RAGPipeline:
    """
    TODO: Combine retriever, reranker, and generator
    """
    
    def __init__(
        self,
        retriever,
        reranker=None,
        generator=None,
        prompt_builder=None
    ):
        """
        TODO: Initialize RAG pipeline
        
        Args:
            retriever: Document retriever
            reranker: Optional reranker
            generator: LLM generator
            prompt_builder: Prompt builder
        """
        raise NotImplementedError("Initialize RAG pipeline")
    
    def query(
        self,
        question: str,
        top_k: int = 5,
        use_reranking: bool = True
    ) -> GenerationResult:
        """
        TODO: Run full RAG pipeline
        
        Steps:
        1. Retrieve documents
        2. Optionally rerank
        3. Build prompt
        4. Generate answer
        5. Return with sources
        
        Args:
            question: User question
            top_k: Number of documents
            use_reranking: Whether to use reranking
            
        Returns:
            Generation result with answer and sources
        """
        raise NotImplementedError("Implement RAG query")


if __name__ == "__main__":
    print("TODO: Test your generator implementation")
