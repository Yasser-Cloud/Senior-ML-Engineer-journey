"""
RAG Retriever Module

TODO: Implement document retrieval for RAG

Learning objectives:
1. Create embeddings for documents and queries
2. Store embeddings in vector database
3. Implement similarity search
4. Add metadata filtering

Reference: LLM Twin Course Lessons 1-3
"""

from typing import List, Optional
import numpy as np


class EmbeddingModel:
    """
    TODO: Implement embedding model wrapper
    
    Consider using:
    - sentence-transformers
    - OpenAI embeddings
    - Hugging Face models
    """
    
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        TODO: Initialize embedding model
        
        Args:
            model_name: Name of the embedding model
        """
        raise NotImplementedError("Initialize embedding model")
    
    def embed_documents(self, texts: List[str]) -> np.ndarray:
        """
        TODO: Create embeddings for documents
        
        Args:
            texts: List of document texts
            
        Returns:
            Array of embeddings
        """
        raise NotImplementedError("Implement document embedding")
    
    def embed_query(self, query: str) -> np.ndarray:
        """
        TODO: Create embedding for query
        
        Args:
            query: Query text
            
        Returns:
            Query embedding
        """
        raise NotImplementedError("Implement query embedding")


class VectorStore:
    """
    TODO: Implement vector store wrapper
    
    Consider using:
    - Qdrant
    - Pinecone
    - Chroma
    - FAISS
    """
    
    def __init__(self, collection_name: str, **kwargs):
        """
        TODO: Initialize vector store
        
        Args:
            collection_name: Name of the collection
        """
        raise NotImplementedError("Initialize vector store")
    
    def add_documents(
        self,
        texts: List[str],
        embeddings: np.ndarray,
        metadatas: List[dict] = None
    ):
        """
        TODO: Add documents to vector store
        
        Args:
            texts: Document texts
            embeddings: Document embeddings
            metadatas: Optional metadata for each document
        """
        raise NotImplementedError("Implement document addition")
    
    def similarity_search(
        self,
        query_embedding: np.ndarray,
        k: int = 5,
        filter: dict = None
    ) -> List[dict]:
        """
        TODO: Find similar documents
        
        Args:
            query_embedding: Query embedding
            k: Number of results
            filter: Optional metadata filter
            
        Returns:
            List of similar documents with scores
        """
        raise NotImplementedError("Implement similarity search")


class Retriever:
    """
    TODO: Implement the retriever that combines embedding and vector store
    """
    
    def __init__(self, embedding_model: EmbeddingModel, vector_store: VectorStore):
        """
        TODO: Initialize retriever
        
        Args:
            embedding_model: Model for creating embeddings
            vector_store: Vector database for storage
        """
        raise NotImplementedError("Initialize retriever")
    
    def index_documents(self, documents: List[dict]):
        """
        TODO: Index documents into vector store
        
        Args:
            documents: List of documents with 'text' and optional 'metadata'
        """
        raise NotImplementedError("Implement document indexing")
    
    def retrieve(self, query: str, k: int = 5) -> List[dict]:
        """
        TODO: Retrieve relevant documents for query
        
        Args:
            query: User query
            k: Number of documents to retrieve
            
        Returns:
            List of relevant documents
        """
        raise NotImplementedError("Implement retrieval")


if __name__ == "__main__":
    print("TODO: Test your retriever implementation")
