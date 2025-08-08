import os
import psycopg2
from psycopg2 import sql, OperationalError
from typing import Optional, List, Dict, Any


class DatabaseManager:
    def __init__(self):
        self.connection = None
        self.cursor = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()

    def connect(self) -> bool:
        """Establish database connection"""
        try:
            self.connection = psycopg2.connect(
                host=os.getenv('FSTR_DB_HOST', 'localhost'),
                port=os.getenv('FSTR_DB_PORT', '5432'),
                dbname=os.getenv('FSTR_DB_NAME', 'postgres'),
                user=os.getenv('FSTR_DB_LOGIN', 'postgres'),
                password=os.getenv('FSTR_DB_PASSWORD', '')
            )
            self.cursor = self.connection.cursor()
            return True
        except OperationalError as e:
            print(f"Database connection failed: {e}")
            return False

    def disconnect(self) -> None:
        """Close database connection"""
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()

    def execute_query(self, query: str, params: Optional[tuple] = None) -> Optional[List[Dict[str, Any]]]:
        """Execute SQL query and return results"""
        try:
            self.cursor.execute(query, params)
            if self.cursor.description:  # If query returns results
                columns = [desc[0] for desc in self.cursor.description]
                return [dict(zip(columns, row)) for row in self.cursor.fetchall()]
            self.connection.commit()
            return None
        except Exception as e:
            self.connection.rollback()
            print(f"Query execution failed: {e}")
            raise

    def create_tables(self) -> None:
        """Initialize database tables"""
        queries = [
            """
            CREATE TABLE IF NOT EXISTS items (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        ]
        for query in queries:
            self.execute_query(query)