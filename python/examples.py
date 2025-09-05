#!/usr/bin/env python3
"""
Example script demonstrating the usage of the modular query architecture.
"""
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from python import QueryManager, Case001Query, Case002Query


def example_run_all_cases():
    """Example: Run all available cases."""
    print("=== Example: Running All Cases ===")
    
    query_manager = QueryManager()
    
    # Get available cases
    available_cases = query_manager.get_available_cases()
    print(f"Available cases: {', '.join(available_cases)}")
    
    # Execute all cases
    try:
        all_results = query_manager.execute_all_cases_with_columns()
        
        for case_name, (column_names, results) in all_results.items():
            print(f"\n--- {case_name.upper()} Results ---")
            print(f"Columns: {column_names}")
            print(f"Row count: {len(results)}")
            
            # Show first 3 rows as sample
            for i, row in enumerate(results[:3]):
                print(f"Row {i+1}: {row}")
            
            if len(results) > 3:
                print(f"... and {len(results) - 3} more rows")
                
    except Exception as e:
        print(f"Error: {e}")


def example_run_single_case():
    """Example: Run a single case directly."""
    print("\n=== Example: Running Single Case (Case001) ===")
    
    try:
        case001 = Case001Query()
        column_names, results = case001.get_results_with_columns()
        
        print(f"Case001 returned {len(results)} rows")
        print(f"Columns: {column_names}")
        
        # Show first few results
        for i, row in enumerate(results[:5]):
            print(f"Row {i+1}: {row}")
            
    except Exception as e:
        print(f"Error: {e}")


def example_run_case_via_manager():
    """Example: Run a specific case via the manager."""
    print("\n=== Example: Running Case via Manager ===")
    
    query_manager = QueryManager()
    
    try:
        # Run case002 specifically
        column_names, results = query_manager.execute_case_with_columns("case002")
        
        print(f"Case002 returned {len(results)} rows")
        print(f"Columns: {column_names}")
        
        # Show first few results
        for i, row in enumerate(results[:5]):
            print(f"Row {i+1}: {row}")
            
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    """Run all examples."""
    
    print("DNS Query Architecture Examples")
    print("=" * 40)
    
    # Set up some example environment variables if not already set
    if not os.getenv("DB_HOST"):
        os.environ["DB_HOST"] = "localhost"
    if not os.getenv("DB_NAME"):
        os.environ["DB_NAME"] = "testdb"
    if not os.getenv("DB_USER"):
        os.environ["DB_USER"] = "postgres"
    
    print(f"Using database: {os.getenv('DB_NAME')} on {os.getenv('DB_HOST')}")
    print()
    
    # Run examples
    example_run_all_cases()
    example_run_single_case()
    example_run_case_via_manager()
    
    print("\n=== Examples Complete ===")
    print("Check the queries/python/README.md for more details!")
