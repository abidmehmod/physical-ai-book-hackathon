from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import Distance, VectorParams
from typing import List, Dict, Any, Optional
import os
from dotenv import load_dotenv
from pydantic import BaseModel

# Load environment variables
load_dotenv()

class QdrantConfig(BaseModel):
    url: str = os.getenv("QDRANT_URL", "")
    api_key: str = os.getenv("QDRANT_API_KEY", "")
    collection_name: str = "content_chunks"
    vector_size: int = 1536  # Default size for OpenAI embeddings
    distance: str = "Cosine"


class QdrantClientUtil:
    """
    Utility class for Qdrant vector database operations
    """
    def __init__(self, config: QdrantConfig = None):
        self.config = config or QdrantConfig()

        if not self.config.url:
            raise ValueError("QDRANT_URL environment variable is required")
        if not self.config.api_key:
            raise ValueError("QDRANT_API_KEY environment variable is required")

        self.client = QdrantClient(
            url=self.config.url,
            api_key=self.config.api_key,
            prefer_grpc=True  # Use gRPC for better performance if available
        )

        # Initialize the collection if it doesn't exist
        self._ensure_collection_exists()

    def _ensure_collection_exists(self):
        """Ensure the collection exists with proper configuration"""
        try:
            collections = self.client.get_collections()
            collection_exists = any(col.name == self.config.collection_name for col in collections.collections)

            if not collection_exists:
                self.client.create_collection(
                    collection_name=self.config.collection_name,
                    vectors_config=VectorParams(
                        size=self.config.vector_size,
                        distance=Distance.COSINE
                    )
                )
                print(f"Created Qdrant collection: {self.config.collection_name}")
            else:
                print(f"Qdrant collection {self.config.collection_name} already exists")
        except Exception as e:
            print(f"Error ensuring collection exists: {e}")
            raise

    async def store_embedding(self, chunk_id: str, vector: List[float], payload: Dict[str, Any]):
        """Store a single embedding with its payload"""
        try:
            self.client.upsert(
                collection_name=self.config.collection_name,
                points=[
                    models.PointStruct(
                        id=chunk_id,
                        vector=vector,
                        payload=payload
                    )
                ]
            )
            return True
        except Exception as e:
            print(f"Error storing embedding: {e}")
            return False

    async def batch_store_embeddings(self, chunk_ids: List[str], vectors: List[List[float]], payloads: List[Dict[str, Any]]):
        """Store multiple embeddings in batch"""
        try:
            points = [
                models.PointStruct(
                    id=chunk_id,
                    vector=vector,
                    payload=payload
                )
                for chunk_id, vector, payload in zip(chunk_ids, vectors, payloads)
            ]

            self.client.upsert(
                collection_name=self.config.collection_name,
                points=points
            )
            return True
        except Exception as e:
            print(f"Error storing batch embeddings: {e}")
            return False

    async def search_similar(self, query_vector: List[float], limit: int = 5, filters: Optional[Dict[str, Any]] = None):
        """Search for similar vectors"""
        try:
            # Convert filters to Qdrant's filter format if provided
            qdrant_filter = None
            if filters:
                conditions = []
                for key, value in filters.items():
                    conditions.append(models.FieldCondition(
                        key=key,
                        match=models.MatchValue(value=value)
                    ))
                if conditions:
                    qdrant_filter = models.Filter(must=conditions)

            results = self.client.search(
                collection_name=self.config.collection_name,
                query_vector=query_vector,
                limit=limit,
                query_filter=qdrant_filter
            )

            return results
        except Exception as e:
            print(f"Error searching similar vectors: {e}")
            return []

    async def retrieve_by_id(self, chunk_id: str):
        """Retrieve a specific chunk by ID"""
        try:
            results = self.client.retrieve(
                collection_name=self.config.collection_name,
                ids=[chunk_id]
            )
            return results[0] if results else None
        except Exception as e:
            print(f"Error retrieving by ID: {e}")
            return None

    async def delete_by_id(self, chunk_id: str):
        """Delete a specific chunk by ID"""
        try:
            self.client.delete(
                collection_name=self.config.collection_name,
                points_selector=models.PointIdsList(
                    points=[chunk_id]
                )
            )
            return True
        except Exception as e:
            print(f"Error deleting by ID: {e}")
            return False

    async def update_payload(self, chunk_id: str, payload: Dict[str, Any]):
        """Update the payload of a specific chunk"""
        try:
            self.client.set_payload(
                collection_name=self.config.collection_name,
                payload=payload,
                points_selector=models.PointIdsList(
                    points=[chunk_id]
                )
            )
            return True
        except Exception as e:
            print(f"Error updating payload: {e}")
            return False

    def get_client(self):
        """Get the raw Qdrant client for advanced operations"""
        return self.client


# Global Qdrant client instance
qdrant_config = QdrantConfig()
qdrant_client = QdrantClientUtil(qdrant_config)


# Convenience functions
async def store_chunk_embedding(chunk_id: str, vector: List[float], payload: Dict[str, Any]):
    """Store a content chunk embedding"""
    return await qdrant_client.store_embedding(chunk_id, vector, payload)


async def search_content_chunks(query_vector: List[float], limit: int = 5, filters: Optional[Dict[str, Any]] = None):
    """Search for similar content chunks"""
    return await qdrant_client.search_similar(query_vector, limit, filters)


async def retrieve_chunk_by_id(chunk_id: str):
    """Retrieve a content chunk by ID"""
    return await qdrant_client.retrieve_by_id(chunk_id)