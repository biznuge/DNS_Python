"""
Base class for database query operations.
Provides common database connection and query execution functionality.
"""
import psycopg2
import os
from abc import ABC, abstractmethod
from typing import List, Tuple, Any, Optional


class BaseQuery(ABC):
    """Abstract base class for database query operations."""
    
    def __init__(self):
        """Initialize with database configuration from environment variables."""
        self.db_config = {
            "host": os.getenv("DB_HOST", "localhost"),
            "port": os.getenv("DB_PORT", "5432"),
            "dbname": os.getenv("DB_NAME", "testdb"),
            "user": os.getenv("DB_USER", "postgres"),
            "password": os.getenv("DB_PASSWORD", "mysecretpassword")
        }
        
    def _get_connection(self) -> psycopg2.extensions.connection:
        """Establish and return a database connection."""
        return psycopg2.connect(**self.db_config)
    
    def _read_sql_file(self, filepath: str) -> Optional[str]:
        """Read SQL query from a file."""
        try:
            with open(filepath, 'r') as f:
                return f.read()
        except FileNotFoundError:
            print(f"Error: SQL file not found at '{filepath}'")
            return None
    
    @abstractmethod
    def get_sql_file_path(self) -> str:
        """Return the path to the SQL file for this query case."""
        pass
    
    @abstractmethod
    def get_use_case_id(self) -> str:
        """Return the use case identifier for this query."""
        pass
    
    def execute_query(self, parameters: Optional[Tuple] = None) -> List[Tuple[Any, ...]]:
        """
        Execute the query and return results.
        
        Args:
            parameters: Optional parameters for parameterized queries
            
        Returns:
            List of result tuples
        """
        conn = None
        try:
            conn = self._get_connection()
            cur = conn.cursor()
            
            sql_query = self._read_sql_file(self.get_sql_file_path())
            if not sql_query:
                return []
            
            if parameters:
                cur.execute(sql_query, parameters)
            else:
                cur.execute(sql_query)
            
            results = cur.fetchall()
            return results
            
        except psycopg2.OperationalError as e:
            print(f"Connection Error: Could not connect to the database. Is it running? Error: {e}")
            return []
        except (Exception, psycopg2.DatabaseError) as error:
            print(f"Database Error: {error}")
            return []
        finally:
            if conn is not None:
                conn.close()
    
    def execute_query_with_columns(self, parameters: Optional[Tuple] = None) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the query and return both column names and results.
        
        Args:
            parameters: Optional parameters for parameterized queries
            
        Returns:
            Tuple of (column_names, results)
        """
        conn = None
        try:
            conn = self._get_connection()
            cur = conn.cursor()
            
            sql_query = self._read_sql_file(self.get_sql_file_path())
            if not sql_query:
                return [], []
            
            if parameters:
                cur.execute(sql_query, parameters)
            else:
                cur.execute(sql_query)
            
            results = cur.fetchall()
            column_names = [desc[0] for desc in cur.description] if cur.description else []
            
            return column_names, results
            
        except psycopg2.OperationalError as e:
            print(f"Connection Error: Could not connect to the database. Is it running? Error: {e}")
            return [], []
        except (Exception, psycopg2.DatabaseError) as error:
            print(f"Database Error: {error}")
            return [], []
        finally:
            if conn is not None:
                conn.close()
