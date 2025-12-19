import asyncpg
import os
from typing import Optional, List, Dict, Any
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from .database import DatabaseConnection

# Load environment variables
load_dotenv()

class NeonClient:
    """
    Specialized client for Neon Postgres with additional features specific to our use case
    """
    def __init__(self):
        self.db_connection = DatabaseConnection()
        self.is_initialized = False

    async def initialize(self):
        """Initialize the Neon client and connection pool"""
        if not self.is_initialized:
            await self.db_connection.initialize_pool()
            await self._setup_tables()
            self.is_initialized = True

    async def _setup_tables(self):
        """Set up required tables for our application"""
        async with self.db_connection.get_db_connection() as conn:
            # Create content_chunks table
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS content_chunks (
                    id TEXT PRIMARY KEY,
                    chapter_id TEXT NOT NULL,
                    module_id TEXT NOT NULL,
                    content TEXT NOT NULL,
                    token_count INTEGER,
                    metadata JSONB,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    relevance_score DOUBLE PRECISION,
                    position_in_chapter INTEGER,
                    heading_context TEXT
                )
            """)

            # Create student_queries table
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS student_queries (
                    id TEXT PRIMARY KEY,
                    student_id TEXT,
                    query_text TEXT NOT NULL,
                    selected_text TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    relevant_chunks TEXT[], -- Array of chunk IDs
                    source_module TEXT,
                    query_type TEXT,
                    is_grounding_query BOOLEAN DEFAULT FALSE,
                    language TEXT DEFAULT 'en'
                )
            """)

            # Create grounded_responses table
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS grounded_responses (
                    id TEXT PRIMARY KEY,
                    query_id TEXT NOT NULL,
                    response_text TEXT NOT NULL,
                    source_chunks TEXT[], -- Array of chunk IDs
                    confidence_score DOUBLE PRECISION,
                    grounding_text TEXT[],
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    citations TEXT[],
                    response_time_ms INTEGER,
                    is_streaming BOOLEAN DEFAULT FALSE,
                    is_final BOOLEAN DEFAULT TRUE
                )
            """)

            # Create user_selections table
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS user_selections (
                    id TEXT PRIMARY KEY,
                    user_id TEXT,
                    content TEXT NOT NULL,
                    chapter_id TEXT NOT NULL,
                    module_id TEXT NOT NULL,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    metadata JSONB,
                    selection_type TEXT DEFAULT 'text',
                    context_before TEXT,
                    context_after TEXT,
                    char_start INTEGER,
                    char_end INTEGER
                )
            """)

            # Create modules table
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS modules (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    number INTEGER NOT NULL,
                    description TEXT,
                    prerequisites TEXT[],
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    word_count INTEGER,
                    estimated_completion_hours DOUBLE PRECISION
                )
            """)

            # Create chapters table
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS chapters (
                    id TEXT PRIMARY KEY,
                    module_id TEXT NOT NULL,
                    title TEXT NOT NULL,
                    number INTEGER NOT NULL,
                    content TEXT NOT NULL,
                    rag_summary TEXT,
                    word_count INTEGER NOT NULL,
                    citations TEXT[],
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    token_count INTEGER,
                    tags TEXT[],
                    estimated_reading_time_minutes INTEGER
                )
            """)

            # Create indexes for performance
            await conn.execute("CREATE INDEX IF NOT EXISTS idx_content_chunks_module ON content_chunks(module_id)")
            await conn.execute("CREATE INDEX IF NOT EXISTS idx_content_chunks_chapter ON content_chunks(chapter_id)")
            await conn.execute("CREATE INDEX IF NOT EXISTS idx_student_queries_timestamp ON student_queries(timestamp)")
            await conn.execute("CREATE INDEX IF NOT EXISTS idx_student_queries_student ON student_queries(student_id)")
            await conn.execute("CREATE INDEX IF NOT EXISTS idx_grounded_responses_query ON grounded_responses(query_id)")
            await conn.execute("CREATE INDEX IF NOT EXISTS idx_user_selections_chapter ON user_selections(chapter_id)")
            await conn.execute("CREATE INDEX IF NOT EXISTS idx_user_selections_module ON user_selections(module_id)")
            await conn.execute("CREATE INDEX IF NOT EXISTS idx_chapters_module ON chapters(module_id)")

            print("Neon Postgres tables created successfully")

    async def get_chunk_by_id(self, chunk_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve a content chunk by ID"""
        async with self.db_connection.get_db_connection() as conn:
            row = await conn.fetchrow(
                "SELECT * FROM content_chunks WHERE id = $1", chunk_id
            )
            return dict(row) if row else None

    async def store_chunk(self, chunk_data: Dict[str, Any]) -> bool:
        """Store a content chunk in the database"""
        async with self.db_connection.get_db_connection() as conn:
            try:
                await conn.execute("""
                    INSERT INTO content_chunks
                    (id, chapter_id, module_id, content, token_count, metadata, relevance_score, position_in_chapter, heading_context)
                    VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9)
                    ON CONFLICT (id)
                    DO UPDATE SET
                        chapter_id = EXCLUDED.chapter_id,
                        module_id = EXCLUDED.module_id,
                        content = EXCLUDED.content,
                        token_count = EXCLUDED.token_count,
                        metadata = EXCLUDED.metadata,
                        relevance_score = EXCLUDED.relevance_score,
                        position_in_chapter = EXCLUDED.position_in_chapter,
                        heading_context = EXCLUDED.heading_context,
                        updated_at = CURRENT_TIMESTAMP
                """,
                chunk_data['id'],
                chunk_data['chapter_id'],
                chunk_data['module_id'],
                chunk_data['content'],
                chunk_data.get('token_count'),
                chunk_data.get('metadata', {}),
                chunk_data.get('relevance_score'),
                chunk_data.get('position_in_chapter'),
                chunk_data.get('heading_context')
                )
                return True
            except Exception as e:
                print(f"Error storing chunk: {e}")
                return False

    async def store_student_query(self, query_data: Dict[str, Any]) -> bool:
        """Store a student query in the database"""
        async with self.db_connection.get_db_connection() as conn:
            try:
                await conn.execute("""
                    INSERT INTO student_queries
                    (id, student_id, query_text, selected_text, relevant_chunks, source_module, query_type, is_grounding_query, language)
                    VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9)
                """,
                query_data['id'],
                query_data.get('student_id'),
                query_data['query_text'],
                query_data.get('selected_text'),
                query_data.get('relevant_chunks', []),
                query_data.get('source_module'),
                query_data.get('query_type'),
                query_data.get('is_grounding_query', False),
                query_data.get('language', 'en')
                )
                return True
            except Exception as e:
                print(f"Error storing student query: {e}")
                return False

    async def store_grounded_response(self, response_data: Dict[str, Any]) -> bool:
        """Store a grounded response in the database"""
        async with self.db_connection.get_db_connection() as conn:
            try:
                await conn.execute("""
                    INSERT INTO grounded_responses
                    (id, query_id, response_text, source_chunks, confidence_score, grounding_text, citations, response_time_ms, is_streaming, is_final)
                    VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10)
                """,
                response_data['id'],
                response_data['query_id'],
                response_data['response_text'],
                response_data.get('source_chunks', []),
                response_data.get('confidence_score'),
                response_data.get('grounding_text', []),
                response_data.get('citations', []),
                response_data.get('response_time_ms'),
                response_data.get('is_streaming', False),
                response_data.get('is_final', True)
                )
                return True
            except Exception as e:
                print(f"Error storing grounded response: {e}")
                return False

    async def get_recent_queries(self, limit: int = 10, student_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get recent student queries, optionally filtered by student ID"""
        async with self.db_connection.get_db_connection() as conn:
            if student_id:
                rows = await conn.fetch(
                    "SELECT * FROM student_queries WHERE student_id = $1 ORDER BY timestamp DESC LIMIT $2",
                    student_id, limit
                )
            else:
                rows = await conn.fetch(
                    "SELECT * FROM student_queries ORDER BY timestamp DESC LIMIT $1",
                    limit
                )
            return [dict(row) for row in rows]

    async def close(self):
        """Close the database connection pool"""
        await self.db_connection.close_pool()


# Global Neon client instance
neon_client = NeonClient()


# Convenience functions
async def init_neon_client():
    """Initialize the Neon client"""
    await neon_client.initialize()


async def get_chunk(chunk_id: str):
    """Get a content chunk by ID"""
    return await neon_client.get_chunk_by_id(chunk_id)


async def store_chunk(chunk_data: Dict[str, Any]):
    """Store a content chunk"""
    return await neon_client.store_chunk(chunk_data)


async def store_query(query_data: Dict[str, Any]):
    """Store a student query"""
    return await neon_client.store_student_query(query_data)


async def store_response(response_data: Dict[str, Any]):
    """Store a grounded response"""
    return await neon_client.store_grounded_response(response_data)


async def get_recent_queries(limit: int = 10, student_id: Optional[str] = None):
    """Get recent queries"""
    return await neon_client.get_recent_queries(limit, student_id)