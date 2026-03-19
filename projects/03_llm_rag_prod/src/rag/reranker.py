"""
RAG Reranker Module

TODO: Implement reranking for better retrieval

Learning objectives:
1. Understand cross-encoder reranking
2. Implement reranking pipeline
3. Compare with bi-encoder retrieval
4. Measure improvement

Reference: LLM Twin Course Lesson 4-5
"""

from typing import List, Tuple
import numpy as np


class Reranker:
    """
    TODO: Implement cross-encoder reranker
    
    Cross-encoders take (query, document) pairs and output
    a relevance score. More accurate but slower than bi-encoders.
    """
    
    def __init__(self, model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"):
        """
        TODO: Initialize reranker model
        
        Popular models:
        - cross-encoder/ms-marco-MiniLM-L-6-v2
        - cross-encoder/ms-marco-MiniLM-L-12-v2
        - BAAI/bge-reranker-base
        
        Args:
            model_name: Name of the cross-encoder model
        """
        raise NotImplementedError("Initialize reranker")
    
    def rerank(
        self,
        query: str,
        documents: List[str],
        top_k: int = None
    ) -> List[Tuple[int, float]]:
        """
        TODO: Rerank documents by relevance to query
        
        Steps:
        1. Create (query, document) pairs
        2. Score each pair with cross-encoder
        3. Sort by score
        4. Return top-k results
        
        Args:
            query: User query
            documents: List of document texts
            top_k: Number of top results to return (None = all)
            
        Returns:
            List of (document_index, score) tuples
        """
        raise NotImplementedError("Implement reranking")


class HybridReranker:
    """
    TODO: Implement hybrid reranking combining multiple signals
    
    Combine:
    - Semantic similarity (from retriever)
    - Cross-encoder score
    - Keyword match (BM25)
    - Any other signals
    """
    
    def __init__(self, weights: dict = None):
        """
        TODO: Initialize hybrid reranker
        
        Args:
            weights: Weights for each signal (should sum to 1)
        """
        raise NotImplementedError("Initialize hybrid reranker")
    
    def rerank(
        self,
        query: str,
        documents: List[dict],
        semantic_scores: List[float]
    ) -> List[dict]:
        """
        TODO: Combine multiple signals for reranking
        
        Args:
            query: User query
            documents: List of documents with text and metadata
            semantic_scores: Similarity scores from retriever
            
        Returns:
            Reranked documents with combined scores
        """
        raise NotImplementedError("Implement hybrid reranking")


if __name__ == "__main__":
    print("TODO: Test your reranker implementation")
