"""
Case 002 query implementation.
Handles postcodes with multi-country analysis (district-based).
"""
import os
from typing import List, Tuple, Any
from ..base_query import BaseQuery


class Case002Query(BaseQuery):
    """Query implementation for Case 002 - District-based postcode analysis."""
    
    def get_sql_file_path(self) -> str:
        """Return the path to the SQL file for case002."""
        return os.path.join(os.path.dirname(__file__), '..', '..', 'sql', 'case002.sql')
    
    def get_parameterized_sql_file_path(self) -> str:
        """Return the path to the parameterized SQL file for case002."""
        return os.path.join(os.path.dirname(__file__), '..', '..', 'sql', 'case002_parameterized.sql')
    
    def get_use_case_id(self) -> str:
        """Return the use case identifier."""
        return "0000002"
    
    def get_results(self) -> List[Tuple[Any, ...]]:
        """
        Execute the case002 query and return results.
        
        Returns:
            List of tuples containing (usecase, POSTCODE, is_multi_country)
        """
        print(f"Executing Case 002 query: District-based postcode analysis...")
        results = self.execute_query()
        print(f"Case 002 returned {len(results)} rows.")
        return results
    
    def get_results_with_columns(self) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the case002 query and return both column names and results.
        
        Returns:
            Tuple of (column_names, results)
        """
        print(f"Executing Case 002 query: District-based postcode analysis...")
        column_names, results = self.execute_query_with_columns()
        print(f"Case 002 returned {len(results)} rows.")
        return column_names, results
    
    def get_results_filtered_by_areas(self, area_values: List[str]) -> List[Tuple[Any, ...]]:
        """
        Execute the case002 query filtered by specific area values.
        Note: This filters districts where the area matches the provided area_values.
        
        Args:
            area_values: List of area values to filter districts by (from Case001)
            
        Returns:
            List of tuples containing (usecase, POSTCODE, is_multi_country)
        """
        if not area_values:
            print("No area values provided for filtering. Returning empty results.")
            return []
            
        print(f"Executing Case 002 query: Districts filtered by {len(area_values)} area values...")
        print(f"Area values: {area_values}")
        
        # Use the parameterized SQL file
        original_sql_path = self.get_sql_file_path()
        self.get_sql_file_path = self.get_parameterized_sql_file_path
        
        try:
            results = self.execute_query((area_values,))
            print(f"Case 002 (filtered) returned {len(results)} rows.")
            return results
        finally:
            # Restore original method
            self.get_sql_file_path = lambda: original_sql_path
    
    def get_results_filtered_by_areas_with_columns(self, area_values: List[str]) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the case002 query filtered by specific area values and return both column names and results.
        Note: This filters districts where the area matches the provided area_values.
        
        Args:
            area_values: List of area values to filter districts by (from Case001)
            
        Returns:
            Tuple of (column_names, results)
        """
        if not area_values:
            print("No area values provided for filtering. Returning empty results.")
            return [], []
            
        print(f"Executing Case 002 query: Districts filtered by {len(area_values)} area values...")
        print(f"Area values: {area_values}")
        
        # Use the parameterized SQL file
        original_sql_path = self.get_sql_file_path()
        self.get_sql_file_path = self.get_parameterized_sql_file_path
        
        try:
            column_names, results = self.execute_query_with_columns((area_values,))
            print(f"Case 002 (filtered) returned {len(results)} rows.")
            return column_names, results
        finally:
            # Restore original method
            self.get_sql_file_path = lambda: original_sql_path
