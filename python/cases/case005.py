"""
Case 005: Property-level analysis.
Returns individual properties (UPRNs) for multi-country postcodes.
"""
import os
from typing import List, Tuple, Any
from ..base_query import BaseQuery


class Case005Query(BaseQuery):
    """Query class for Case 005: Property-level postcode analysis."""
    
    def get_sql_file_path(self) -> str:
        """Return the path to the SQL file for Case 005."""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(current_dir, "..", "..", "sql", "case005.sql")
    
    def get_parameterized_sql_file_path(self) -> str:
        """Return the path to the parameterized SQL file for Case 005."""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(current_dir, "..", "..", "sql", "case005_parameterized.sql")
    
    def get_use_case_id(self) -> str:
        """Return the use case identifier for Case 005."""
        return "0000005"
    
    def get_results(self) -> List[Tuple[Any, ...]]:
        """
        Execute the case005 query and return results.
        
        Returns:
            List of tuples containing (usecase, UPRN, POSTCODE, is_multi_country, _area, _district, _sector, _postcode, _uprn, country, town_name, administrative_area)
        """
        print(f"Executing Case 005 query: Property-based postcode analysis...")
        results = self.execute_query()
        print(f"Case 005 returned {len(results)} rows.")
        return results
    
    def get_results_with_columns(self) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the case005 query and return both column names and results.
        
        Returns:
            Tuple of (column_names, results)
        """
        print(f"Executing Case 005 query: Property-based postcode analysis...")
        column_names, results = self.execute_query_with_columns()
        print(f"Case 005 returned {len(results)} rows.")
        return column_names, results
    
    def get_results_filtered_by_postcodes(self, postcode_values: List[str]) -> List[Tuple[Any, ...]]:
        """
        Execute the case005 query filtered by specific postcode values.
        Note: This returns individual properties where the postcode matches the provided postcode_values.
        
        Args:
            postcode_values: List of postcode values to filter properties by (from Case004 multi-country postcodes)
            
        Returns:
            List of tuples containing (usecase, UPRN, POSTCODE, is_multi_country, _area, _district, _sector, _postcode, _uprn, country, town_name, administrative_area)
        """
        if not postcode_values:
            print("No postcode values provided for filtering. Returning empty results.")
            return []
            
        print(f"Executing Case 005 query: Properties filtered by {len(postcode_values)} postcode values...")
        print(f"Postcode values: {postcode_values}")
        
        # Use the parameterized SQL file
        original_sql_path = self.get_sql_file_path()
        self.get_sql_file_path = self.get_parameterized_sql_file_path
        
        try:
            results = self.execute_query((postcode_values,))
            print(f"Case 005 (filtered) returned {len(results)} rows.")
            return results
        finally:
            # Restore original method
            self.get_sql_file_path = lambda: original_sql_path
    
    def get_results_filtered_by_postcodes_with_columns(self, postcode_values: List[str]) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute the case005 query filtered by specific postcode values, returning both column names and results.
        
        Args:
            postcode_values: List of postcode values to filter properties by (from Case004 multi-country postcodes)
            
        Returns:
            Tuple of (column_names, results)
        """
        if not postcode_values:
            print("No postcode values provided for filtering. Returning empty results.")
            return [], []
            
        print(f"Executing Case 005 query: Properties filtered by {len(postcode_values)} postcode values...")
        print(f"Postcode values: {postcode_values}")
        
        # Use the parameterized SQL file
        original_sql_path = self.get_sql_file_path()
        self.get_sql_file_path = self.get_parameterized_sql_file_path
        
        try:
            column_names, results = self.execute_query_with_columns((postcode_values,))
            print(f"Case 005 (filtered) returned {len(results)} rows.")
            return column_names, results
        finally:
            # Restore original method
            self.get_sql_file_path = lambda: original_sql_path
