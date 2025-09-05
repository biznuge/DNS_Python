"""
Query manager for handling multiple case queries.
Provides a clean interface to execute all available query cases.
"""
from typing import Dict, List, Tuple, Any, Type
from .base_query import BaseQuery
from .cases.case001 import Case001Query
from .cases.case002 import Case002Query
from .cases.case003 import Case003Query
from .cases.case004 import Case004Query
from .cases.case005 import Case005Query


class QueryManager:
    """Manages and executes multiple query cases."""
    
    def __init__(self):
        """Initialize the query manager with available cases."""
        self.query_cases: Dict[str, Type[BaseQuery]] = {
            "case001": Case001Query,
            "case002": Case002Query,
            "case003": Case003Query,
            "case004": Case004Query,
            "case005": Case005Query,
        }
    
    def get_available_cases(self) -> List[str]:
        """Return a list of available query cases."""
        return list(self.query_cases.keys())
    
    def execute_case(self, case_name: str) -> List[Tuple[Any, ...]]:
        """
        Execute a specific query case.
        
        Args:
            case_name: Name of the case to execute (e.g., "case001")
            
        Returns:
            List of result tuples
        """
        if case_name not in self.query_cases:
            raise ValueError(f"Unknown case: {case_name}. Available cases: {self.get_available_cases()}")
        
        query_class = self.query_cases[case_name]
        query_instance = query_class()
        return query_instance.get_results()
    
    def execute_case_with_columns(self, case_name: str) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        """
        Execute a specific query case and return both column names and results.
        
        Args:
            case_name: Name of the case to execute (e.g., "case001")
            
        Returns:
            Tuple of (column_names, results)
        """
        if case_name not in self.query_cases:
            raise ValueError(f"Unknown case: {case_name}. Available cases: {self.get_available_cases()}")
        
        query_class = self.query_cases[case_name]
        query_instance = query_class()
        return query_instance.get_results_with_columns()
    
    def execute_all_cases(self) -> Dict[str, List[Tuple[Any, ...]]]:
        """
        Execute all available query cases.
        
        Returns:
            Dictionary mapping case names to their results
        """
        results = {}
        for case_name in self.query_cases:
            print(f"\n--- Executing {case_name} ---")
            try:
                results[case_name] = self.execute_case(case_name)
            except Exception as e:
                print(f"Error executing {case_name}: {e}")
                results[case_name] = []
        return results
    
    def execute_all_cases_with_columns(self) -> Dict[str, Tuple[List[str], List[Tuple[Any, ...]]]]:
        """
        Execute all available query cases with column information.
        
        Returns:
            Dictionary mapping case names to their (column_names, results) tuples
        """
        results = {}
        for case_name in self.query_cases:
            print(f"\n--- Executing {case_name} ---")
            try:
                results[case_name] = self.execute_case_with_columns(case_name)
            except Exception as e:
                print(f"Error executing {case_name}: {e}")
                results[case_name] = ([], [])
        return results
