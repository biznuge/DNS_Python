"""
Case 004 query implementation.
Handles postcodes with multi-country analysis (postcode-based).
"""
import os
from typing import List, Tuple, Any
from ..base_query import BaseQuery


class Case004Query(BaseQuery):
    """Query implementation for Case 004 - Postcode-based analysis."""
    
    def get_sql_file_path(self) -> str:
        """Return the path to the SQL file for case004."""
        return os.path.join(os.path.dirname(__file__), '..', '..', 'sql', 'case004.sql')
    
    def get_parameterized_sql_file_path(self) -> str:
        """Return the path to the parameterized SQL file for case004."""
        return os.path.join(os.path.dirname(__file__), '..', '..', 'sql', 'case004_parameterized.sql')
    
    def get_use_case_id(self) -> str:
        """Return the use case identifier."""
        return "0000004"
    
    def get_results(self) -> List[Tuple[Any, ...]]:
        """
        Execute the case004 query and return results.
        
        Returns:
            List of tuples containing (usecase, POSTCODE, is_multi_country, _area, _district, _sector, _postcode)
        """
        print(f"Executing Case 004 query: Postcode-based analysis...")
        results = self.execute_query()
        print(f"Case 004 returned {len(results)} rows.")
        return results
    
    def get_results_with_columns(self) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the case004 query and return both column names and results.
        
        Returns:
            Tuple of (column_names, results)
        """
        print(f"Executing Case 004 query: Postcode-based analysis...")
        column_names, results = self.execute_query_with_columns()
        print(f"Case 004 returned {len(results)} rows.")
        return column_names, results
    
    def get_results_filtered_by_sectors(self, sector_values: List[str]) -> List[Tuple[Any, ...]]:
        """
        Execute the case004 query filtered by specific sector values.
        Note: This filters postcodes where the sector matches the provided sector_values.
        
        Args:
            sector_values: List of sector values to filter postcodes by (from Case003)
            
        Returns:
            List of tuples containing (usecase, POSTCODE, is_multi_country, _area, _district, _sector, _postcode)
        """
        if not sector_values:
            print("No sector values provided for filtering. Returning empty results.")
            return []
            
        print(f"Executing Case 004 query: Postcodes filtered by {len(sector_values)} sector values...")
        print(f"Sector values: {sector_values}")
        
        # Use the parameterized SQL file
        original_sql_path = self.get_sql_file_path()
        self.get_sql_file_path = self.get_parameterized_sql_file_path
        
        try:
            results = self.execute_query((sector_values,))
            print(f"Case 004 (filtered) returned {len(results)} rows.")
            return results
        finally:
            # Restore original method
            self.get_sql_file_path = lambda: original_sql_path
    
    def get_results_filtered_by_sectors_with_columns(self, sector_values: List[str]) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the case004 query filtered by specific sector values and return both column names and results.
        Note: This filters postcodes where the sector matches the provided sector_values.
        
        Args:
            sector_values: List of sector values to filter postcodes by (from Case003)
            
        Returns:
            Tuple of (column_names, results)
        """
        if not sector_values:
            print("No sector values provided for filtering. Returning empty results.")
            return [], []
            
        print(f"Executing Case 004 query: Postcodes filtered by {len(sector_values)} sector values...")
        print(f"Sector values: {sector_values}")
        
        # Use the parameterized SQL file
        original_sql_path = self.get_sql_file_path()
        self.get_sql_file_path = self.get_parameterized_sql_file_path
        
        try:
            column_names, results = self.execute_query_with_columns((sector_values,))
            print(f"Case 004 (filtered) returned {len(results)} rows.")
            return column_names, results
        finally:
            # Restore original method
            self.get_sql_file_path = lambda: original_sql_path
