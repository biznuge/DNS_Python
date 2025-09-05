"""
Case 001 query implementation.
Handles postcodes with multi-country analysis (area-based).
"""
import os
from typing import List, Tuple, Any
from ..base_query import BaseQuery


class Case001Query(BaseQuery):
    """Query implementation for Case 001 - Area-based postcode analysis."""
    
    def get_sql_file_path(self) -> str:
        """Return the path to the SQL file for case001."""
        return os.path.join(os.path.dirname(__file__), '..', '..', 'sql', 'case001.sql')
    
    def get_use_case_id(self) -> str:
        """Return the use case identifier."""
        return "0000001"
    
    def get_results(self) -> List[Tuple[Any, ...]]:
        """
        Execute the case001 query and return results.
        
        Returns:
            List of tuples containing (usecase, POSTCODE, is_multi_country)
        """
        print(f"Executing Case 001 query: Area-based postcode analysis...")
        results = self.execute_query()
        print(f"Case 001 returned {len(results)} rows.")
        return results
    
    def get_results_with_columns(self) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the case001 query and return both column names and results.
        
        Returns:
            Tuple of (column_names, results)
        """
        print(f"Executing Case 001 query: Area-based postcode analysis...")
        column_names, results = self.execute_query_with_columns()
        print(f"Case 001 returned {len(results)} rows.")
        return column_names, results
