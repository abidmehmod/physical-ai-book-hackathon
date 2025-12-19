import asyncpg
import os
from typing import Optional
from contextlib import asynccontextmanager
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class DatabaseConnection:
    """
    Utility class for database connections to Neon Postgres
    """
    def __init__(self):
        self.database_url = os.getenv("NEON_DATABASE_URL")
        if not self.database_url:
            raise ValueError("NEON_DATABASE_URL environment variable is required")
        self.pool: Optional[asyncpg.Pool] = None

    async def initialize_pool(self):
        """Initialize the connection pool"""
        try:
            self.pool = await asyncpg.create_pool(
                dsn=self.database_url,
                min_size=5,
                max_size=20,
                command_timeout=60,
                ssl="require" if "sslmode=require" in self.database_url else None
            )
            print("Database connection pool initialized successfully")
        except Exception as e:
            print(f"Error initializing database connection pool: {e}")
            raise

    async def get_connection(self):
        """Get a connection from the pool"""
        if not self.pool:
            await self.initialize_pool()
        return self.pool

    @asynccontextmanager
    async def get_db_connection(self):
        """Context manager to get a database connection"""
        if not self.pool:
            await self.initialize_pool()
        conn = await self.pool.acquire()
        try:
            yield conn
        finally:
            await self.pool.release(conn)

    async def close_pool(self):
        """Close the connection pool"""
        if self.pool:
            await self.pool.close()

    async def test_connection(self):
        """Test the database connection"""
        try:
            async with self.get_db_connection() as conn:
                result = await conn.fetchval("SELECT 1")
                return result == 1
        except Exception as e:
            print(f"Database connection test failed: {e}")
            return False


# Global database instance
db_instance = DatabaseConnection()


# Convenience functions
async def get_db_connection():
    """Get a database connection from the global instance"""
    return await db_instance.get_db_connection()


async def test_db_connection():
    """Test the global database connection"""
    return await db_instance.test_connection()