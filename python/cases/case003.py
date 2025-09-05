"""
Case 003 query implementation.
Handles postcodes with multi-country analysis (sector-based).
"""
import os
from typing import List, Tuple, Any
from ..base_query import BaseQuery


class Case003Query(BaseQuery):
    """Query implementation for Case 003 - Sector-based postcode analysis."""
    
    def get_sql_file_path(self) -> str:
        """Return the path to the SQL file for case003."""
        return os.path.join(os.path.dirname(__file__), '..', '..', 'sql', 'case003.sql')
    
    def get_parameterized_sql_file_path(self) -> str:
        """Return the path to the parameterized SQL file for case003."""
        return os.path.join(os.path.dirname(__file__), '..', '..', 'sql', 'case003_parameterized.sql')
    
    def get_use_case_id(self) -> str:
        """Return the use case identifier."""
        return "0000003"
    
    def get_results(self) -> List[Tuple[Any, ...]]:
        """
        Execute the case003 query and return results.
        
        Returns:
            List of tuples containing (usecase, POSTCODE, is_multi_country)
        """
        print(f"Executing Case 003 query: Sector-based postcode analysis...")
        results = self.execute_query()
        print(f"Case 003 returned {len(results)} rows.")
        return results
    
    def get_results_with_columns(self) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the case003 query and return both column names and results.
        
        Returns:
            Tuple of (column_names, results)
        """
        print(f"Executing Case 003 query: Sector-based postcode analysis...")
        column_names, results = self.execute_query_with_columns()
        print(f"Case 003 returned {len(results)} rows.")
        return column_names, results
    
    def get_results_filtered_by_districts(self, district_values: List[str]) -> List[Tuple[Any, ...]]:
        """
        Execute the case003 query filtered by specific district values.
        Note: This filters sectors where the district matches the provided district_values.
        
        Args:
            district_values: List of district values to filter sectors by (from Case002)
            
        Returns:
            List of tuples containing (usecase, POSTCODE, is_multi_country)
        """
        if not district_values:
            print("No district values provided for filtering. Returning empty results.")
            return []
            
        print(f"Executing Case 003 query: Sectors filtered by {len(district_values)} district values...")
        print(f"District values: {district_values}")
        
        # Use the parameterized SQL file
        original_sql_path = self.get_sql_file_path()
        self.get_sql_file_path = self.get_parameterized_sql_file_path
        
        try:
            results = self.execute_query((district_values,))
            print(f"Case 003 (filtered) returned {len(results)} rows.")
            return results
        finally:
            # Restore original method
            self.get_sql_file_path = lambda: original_sql_path
    
    def get_results_filtered_by_districts_with_columns(self, district_values: List[str]) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the case003 query filtered by specific district values and return both column names and results.
        Note: This filters sectors where the district matches the provided district_values.
        
        Args:
            district_values: List of district values to filter sectors by (from Case002)
            
        Returns:
            Tuple of (column_names, results)
        """
        if not district_values:
            print("No district values provided for filtering. Returning empty results.")
            return [], []
            
        print(f"Executing Case 003 query: Sectors filtered by {len(district_values)} district values...")
        print(f"District values: {district_values}")
        
        # Use the parameterized SQL file
        original_sql_path = self.get_sql_file_path()
        self.get_sql_file_path = self.get_parameterized_sql_file_path
        
        try:
            column_names, results = self.execute_query_with_columns((district_values,))
            print(f"Case 003 (filtered) returned {len(results)} rows.")
            return column_names, results
        finally:
            # Restore original method
            self.get_sql_file_path = lambda: original_sql_path
