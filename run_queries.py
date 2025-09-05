"""
Clean query runner using modular query architecture.
Executes DNS project queries using the queries.python modules.
"""
import os
from python import QueryManager


def print_results(case_name: str, column_names: list, results: list):
    """Print query results in a formatted table."""
    print(f"\n--- Results from {case_name.upper()} ---")
    if results:
        # Print column headers
        print(f"{' | '.join(column_names)}")
        print("-" * (len(' | '.join(column_names)) + 10))
        
        # Print each row
        for row in results:
            print(f"{' | '.join(map(str, row))}")
        
        print(f"\nTotal rows: {len(results)}")
    else:
        print("No results returned.")


def main():
    """
    Main function to execute all query cases using the modular architecture.
    """
    # Display database configuration
    print("--- DNS Query Runner ---")
    print(f"Database Host: {os.getenv('DB_HOST', 'localhost')}")
    print(f"Database Name: {os.getenv('DB_NAME', 'testdb')}")
    print(f"Database User: {os.getenv('DB_USER', 'postgres')}")
    print("-" * 40)
    
    # Initialize the query manager
    query_manager = QueryManager()
    
    # Get available cases
    available_cases = query_manager.get_available_cases()
    print(f"Available query cases: {', '.join(available_cases)}")
    
    try:
        # Execute all cases with column information
        all_results = query_manager.execute_all_cases_with_columns()
        
        # Display results for each case
        for case_name, (column_names, results) in all_results.items():
            print_results(case_name, column_names, results)
            
    except Exception as e:
        print(f"Error executing queries: {e}")


def run_single_case(case_name: str):
    """
    Run a single query case.
    
    Args:
        case_name: Name of the case to execute (e.g., "case001")
    """
    print(f"--- Running Single Case: {case_name.upper()} ---")
    
    query_manager = QueryManager()
    
    try:
        column_names, results = query_manager.execute_case_with_columns(case_name)
        print_results(case_name, column_names, results)
        
    except Exception as e:
        print(f"Error executing {case_name}: {e}")


def run_chained_queries():
    """
    Business logic function that chains Case001 and Case002.
    
    Executes Case001, filters for multi-country results (is_multi_country = 'Y'),
    extracts their area values, and feeds them into Case002 as parameters.
    """
    print("=== Running Chained Query Business Logic ===")
    print("Step 1: Execute Case001 to get multi-country areas")
    print("Step 2: Use those areas to filter Case002 results")
    print("-" * 50)
    
    from python.cases.case001 import Case001Query
    from python.cases.case002 import Case002Query
    
    try:
        # Step 1: Execute Case001
        case001 = Case001Query()
        case001_columns, case001_results = case001.get_results_with_columns()
        
        print_results("case001", case001_columns, case001_results)
        
        if not case001_results:
            print("No results from Case001. Cannot proceed with chaining.")
            return
        
        # Step 2: Filter for multi-country results and extract area values
        print("\n--- Analyzing Case001 Results ---")
        
        # Find the column indices
        try:
            postcode_idx = case001_columns.index('postcode')  # Try lowercase first
        except ValueError:
            try:
                postcode_idx = case001_columns.index('POSTCODE')  # Try uppercase
            except ValueError:
                print("Error: Could not find POSTCODE column in Case001 results")
                return
        
        try:
            multi_country_idx = case001_columns.index('is_multi_country')
        except ValueError:
            print("Error: Could not find is_multi_country column in Case001 results")
            return
        
        # Extract area values where is_multi_country = 'Y'
        multi_country_areas = []
        for row in case001_results:
            if row[multi_country_idx] == 'Y':
                multi_country_areas.append(row[postcode_idx])
        
        print(f"Found {len(multi_country_areas)} multi-country areas from Case001:")
        for area in multi_country_areas[:10]:  # Show first 10
            print(f"  - {area}")
        if len(multi_country_areas) > 10:
            print(f"  ... and {len(multi_country_areas) - 10} more areas")
        
        if not multi_country_areas:
            print("No multi-country areas found. Case002 will not be filtered.")
            return
        
        # Step 3: Execute Case002 with the filtered areas
        print(f"\n--- Executing Case002 filtered by {len(multi_country_areas)} areas ---")
        case002 = Case002Query()
        case002_columns, case002_results = case002.get_results_filtered_by_areas_with_columns(multi_country_areas)
        
        print_results("case002_filtered", case002_columns, case002_results)
        
        # Summary
        print("\n=== Chained Query Summary ===")
        print(f"Case001 total results: {len(case001_results)}")
        print(f"Multi-country areas found: {len(multi_country_areas)}")
        print(f"Case002 filtered results: {len(case002_results)}")
        
    except Exception as e:
        print(f"Error in chained query execution: {e}")
        import traceback
        traceback.print_exc()


def run_full_cascade_queries():
    """
    Extended business logic function that runs the full cascade: Case001 → Case002 → Case003.
    
    Executes the complete pipeline:
    1. Case001: Find multi-country areas
    2. Case002: Find multi-country districts within those areas  
    3. Case003: Find multi-country sectors within those districts
    """
    print("=== Running Full Cascade Query Pipeline ===")
    print("Step 1: Execute Case001 to get multi-country areas")
    print("Step 2: Use those areas to filter Case002 districts")
    print("Step 3: Use those districts to filter Case003 sectors")
    print("-" * 60)
    
    from python.cases.case001 import Case001Query
    from python.cases.case002 import Case002Query
    from python.cases.case003 import Case003Query
    
    try:
        # Step 1: Execute Case001
        print("=== STEP 1: Case001 (Areas) ===")
        case001 = Case001Query()
        case001_columns, case001_results = case001.get_results_with_columns()
        
        print_results("case001", case001_columns, case001_results)
        
        if not case001_results:
            print("No results from Case001. Cannot proceed with cascade.")
            return
        
        # Extract multi-country areas from Case001
        print("\n--- Analyzing Case001 Results ---")
        
        try:
            postcode_idx = case001_columns.index('postcode')
        except ValueError:
            try:
                postcode_idx = case001_columns.index('POSTCODE')
            except ValueError:
                print("Error: Could not find POSTCODE column in Case001 results")
                return
        
        try:
            multi_country_idx = case001_columns.index('is_multi_country')
        except ValueError:
            print("Error: Could not find is_multi_country column in Case001 results")
            return
        
        multi_country_areas = []
        for row in case001_results:
            if row[multi_country_idx] == 'Y':
                multi_country_areas.append(row[postcode_idx])
        
        print(f"Found {len(multi_country_areas)} multi-country areas from Case001: {multi_country_areas}")
        
        if not multi_country_areas:
            print("No multi-country areas found. Cascade stops here.")
            return
        
        # Step 2: Execute Case002 with filtered areas
        print(f"\n=== STEP 2: Case002 (Districts) ===")
        case002 = Case002Query()
        case002_columns, case002_results = case002.get_results_filtered_by_areas_with_columns(multi_country_areas)
        
        print_results("case002_filtered", case002_columns, case002_results)
        
        if not case002_results:
            print("No results from Case002. Cannot proceed to Case003.")
            return
        
        # Extract multi-country districts from Case002
        print("\n--- Analyzing Case002 Results ---")
        
        try:
            case002_postcode_idx = case002_columns.index('postcode')
        except ValueError:
            try:
                case002_postcode_idx = case002_columns.index('POSTCODE')
            except ValueError:
                print("Error: Could not find POSTCODE column in Case002 results")
                return
        
        try:
            case002_multi_country_idx = case002_columns.index('is_multi_country')
        except ValueError:
            print("Error: Could not find is_multi_country column in Case002 results")
            return
        
        multi_country_districts = []
        for row in case002_results:
            if row[case002_multi_country_idx] == 'Y':
                multi_country_districts.append(row[case002_postcode_idx])
        
        print(f"Found {len(multi_country_districts)} multi-country districts from Case002: {multi_country_districts}")
        
        if not multi_country_districts:
            print("No multi-country districts found. Cascade stops here.")
            return
        
        # Step 3: Execute Case003 with filtered districts
        print(f"\n=== STEP 3: Case003 (Sectors) ===")
        case003 = Case003Query()
        case003_columns, case003_results = case003.get_results_filtered_by_districts_with_columns(multi_country_districts)
        
        print_results("case003_filtered", case003_columns, case003_results)
        
        # Final Summary
        print("\n=== Full Cascade Summary ===")
        print(f"Case001 total results: {len(case001_results)}")
        print(f"Multi-country areas found: {len(multi_country_areas)}")
        print(f"Case002 filtered results: {len(case002_results)}")
        print(f"Multi-country districts found: {len(multi_country_districts)}")
        print(f"Case003 filtered results: {len(case003_results)}")
        
        # Show the cascading filter effect
        print(f"\nCascading Filter Effect:")
        print(f"  Areas (Case001): {len(case001_results)} → {len(multi_country_areas)} multi-country")
        print(f"  Districts (Case002): {len(case002_results)} → {len(multi_country_districts)} multi-country")
        print(f"  Sectors (Case003): {len(case003_results)} total")
        
    except Exception as e:
        print(f"Error in cascade query execution: {e}")
        import traceback
        traceback.print_exc()


def run_complete_cascade_queries():
    """
    Complete business logic function that runs the full 4-level cascade: Case001 → Case002 → Case003 → Case004.
    
    Executes the complete pipeline:
    1. Case001: Find multi-country areas
    2. Case002: Find multi-country districts within those areas  
    3. Case003: Find sectors within those districts
    4. Case004: Find postcodes within those sectors
    """
    print("=== Running Complete 4-Level Cascade Query Pipeline ===")
    print("Step 1: Execute Case001 to get multi-country areas")
    print("Step 2: Use those areas to filter Case002 districts")
    print("Step 3: Use those districts to filter Case003 sectors")
    print("Step 4: Use those sectors to filter Case004 postcodes")
    print("-" * 70)
    
    from python.cases.case001 import Case001Query
    from python.cases.case002 import Case002Query
    from python.cases.case003 import Case003Query
    from python.cases.case004 import Case004Query
    
    try:
        # Step 1: Execute Case001
        print("=== STEP 1: Case001 (Areas) ===")
        case001 = Case001Query()
        case001_columns, case001_results = case001.get_results_with_columns()
        
        print_results("case001", case001_columns, case001_results)
        
        if not case001_results:
            print("No results from Case001. Cannot proceed with cascade.")
            return
        
        # Extract multi-country areas from Case001
        print("\n--- Analyzing Case001 Results ---")
        
        try:
            postcode_idx = case001_columns.index('postcode')
        except ValueError:
            try:
                postcode_idx = case001_columns.index('POSTCODE')
            except ValueError:
                print("Error: Could not find POSTCODE column in Case001 results")
                return
        
        try:
            multi_country_idx = case001_columns.index('is_multi_country')
        except ValueError:
            print("Error: Could not find is_multi_country column in Case001 results")
            return
        
        multi_country_areas = []
        for row in case001_results:
            if row[multi_country_idx] == 'Y':
                multi_country_areas.append(row[postcode_idx])
        
        print(f"Found {len(multi_country_areas)} multi-country areas from Case001: {multi_country_areas}")
        
        if not multi_country_areas:
            print("No multi-country areas found. Cascade stops here.")
            return
        
        # Step 2: Execute Case002 with filtered areas
        print(f"\n=== STEP 2: Case002 (Districts) ===")
        case002 = Case002Query()
        case002_columns, case002_results = case002.get_results_filtered_by_areas_with_columns(multi_country_areas)
        
        print_results("case002_filtered", case002_columns, case002_results)
        
        if not case002_results:
            print("No results from Case002. Cannot proceed to Case003.")
            return
        
        # Extract multi-country districts from Case002
        print("\n--- Analyzing Case002 Results ---")
        
        try:
            case002_postcode_idx = case002_columns.index('postcode')
        except ValueError:
            try:
                case002_postcode_idx = case002_columns.index('POSTCODE')
            except ValueError:
                print("Error: Could not find POSTCODE column in Case002 results")
                return
        
        try:
            case002_multi_country_idx = case002_columns.index('is_multi_country')
        except ValueError:
            print("Error: Could not find is_multi_country column in Case002 results")
            return
        
        multi_country_districts = []
        for row in case002_results:
            if row[case002_multi_country_idx] == 'Y':
                multi_country_districts.append(row[case002_postcode_idx])
        
        print(f"Found {len(multi_country_districts)} multi-country districts from Case002: {multi_country_districts}")
        
        if not multi_country_districts:
            print("No multi-country districts found. Cascade stops here.")
            return
        
        # Step 3: Execute Case003 with filtered districts
        print(f"\n=== STEP 3: Case003 (Sectors) ===")
        case003 = Case003Query()
        case003_columns, case003_results = case003.get_results_filtered_by_districts_with_columns(multi_country_districts)
        
        print_results("case003_filtered", case003_columns, case003_results)
        
        # Final Summary
        print("\n=== Complete 4-Level Cascade Summary ===")
        print(f"Case001 total results: {len(case001_results)}")
        print(f"Multi-country areas found: {len(multi_country_areas)}")
        print(f"Case002 filtered results: {len(case002_results)}")
        print(f"Multi-country districts found: {len(multi_country_districts)}")
        print(f"Case003 filtered results: {len(case003_results)}")
        
        # Show the cascading filter effect
        print(f"\nComplete Cascading Filter Effect:")
        print(f"  Areas (Case001): {len(case001_results)} → {len(multi_country_areas)} multi-country")
        print(f"  Districts (Case002): {len(case002_results)} → {len(multi_country_districts)} multi-country")
        print(f"  Sectors (Case003): {len(case003_results)} total")
        
    except Exception as e:
        print(f"Error in complete cascade query execution: {e}")
        import traceback
        traceback.print_exc()


def run_ultimate_cascade_queries():
    """
    Ultimate business logic function that runs the complete 5-level cascade: Case001 → Case002 → Case003 → Case004 → Case005.
    
    Executes the complete pipeline:
    1. Case001: Find multi-country areas
    2. Case002: Find multi-country districts within those areas  
    3. Case003: Find multi-country sectors within those districts
    4. Case004: Find multi-country postcodes within those sectors
    5. Case005: Find individual properties within those multi-country postcodes
    """
    print("=== Running Ultimate 5-Level Cascade Query Pipeline ===")
    print("Step 1: Execute Case001 to get multi-country areas")
    print("Step 2: Use those areas to filter Case002 districts")
    print("Step 3: Use those districts to filter Case003 sectors")
    print("Step 4: Use those sectors to filter Case004 postcodes")
    print("Step 5: Use those multi-country postcodes to filter Case005 properties")
    print("-" * 80)
    
    from python.cases.case001 import Case001Query
    from python.cases.case002 import Case002Query
    from python.cases.case003 import Case003Query
    from python.cases.case004 import Case004Query
    from python.cases.case005 import Case005Query
    
    try:
        # Step 1: Execute Case001
        print("=== STEP 1: Case001 (Areas) ===")
        case001 = Case001Query()
        case001_columns, case001_results = case001.get_results_with_columns()
        
        print_results("case001", case001_columns, case001_results)
        
        if not case001_results:
            print("No results from Case001. Cannot proceed with cascade.")
            return
        
        # Extract multi-country areas from Case001
        print("\n--- Analyzing Case001 Results ---")
        
        try:
            postcode_idx = case001_columns.index('postcode')
        except ValueError:
            try:
                postcode_idx = case001_columns.index('POSTCODE')
            except ValueError:
                print("Error: Could not find POSTCODE column in Case001 results")
                return
        
        try:
            multi_country_idx = case001_columns.index('is_multi_country')
        except ValueError:
            print("Error: Could not find is_multi_country column in Case001 results")
            return
        
        multi_country_areas = []
        for row in case001_results:
            if row[multi_country_idx] == 'Y':
                multi_country_areas.append(row[postcode_idx])
        
        print(f"Found {len(multi_country_areas)} multi-country areas from Case001: {multi_country_areas}")
        
        if not multi_country_areas:
            print("No multi-country areas found. Cascade stops here.")
            return
        
        # Step 2: Execute Case002 with filtered areas
        print(f"\n=== STEP 2: Case002 (Districts) ===")
        case002 = Case002Query()
        case002_columns, case002_results = case002.get_results_filtered_by_areas_with_columns(multi_country_areas)
        
        print_results("case002_filtered", case002_columns, case002_results)
        
        if not case002_results:
            print("No results from Case002. Cannot proceed to Case003.")
            return
        
        # Extract multi-country districts from Case002
        print("\n--- Analyzing Case002 Results ---")
        
        try:
            case002_postcode_idx = case002_columns.index('postcode')
        except ValueError:
            try:
                case002_postcode_idx = case002_columns.index('POSTCODE')
            except ValueError:
                print("Error: Could not find POSTCODE column in Case002 results")
                return
        
        try:
            case002_multi_country_idx = case002_columns.index('is_multi_country')
        except ValueError:
            print("Error: Could not find is_multi_country column in Case002 results")
            return
        
        multi_country_districts = []
        for row in case002_results:
            if row[case002_multi_country_idx] == 'Y':
                multi_country_districts.append(row[case002_postcode_idx])
        
        print(f"Found {len(multi_country_districts)} multi-country districts from Case002: {multi_country_districts}")
        
        if not multi_country_districts:
            print("No multi-country districts found. Cascade stops here.")
            return
        
        # Step 3: Execute Case003 with filtered districts
        print(f"\n=== STEP 3: Case003 (Sectors) ===")
        case003 = Case003Query()
        case003_columns, case003_results = case003.get_results_filtered_by_districts_with_columns(multi_country_districts)
        
        print_results("case003_filtered", case003_columns, case003_results)
        
        if not case003_results:
            print("No results from Case003. Cannot proceed to Case004.")
            return
        
        # Extract multi-country sectors from Case003
        print("\n--- Analyzing Case003 Results ---")
        
        try:
            case003_postcode_idx = case003_columns.index('postcode')
        except ValueError:
            try:
                case003_postcode_idx = case003_columns.index('POSTCODE')
            except ValueError:
                print("Error: Could not find POSTCODE column in Case003 results")
                return
        
        try:
            case003_multi_country_idx = case003_columns.index('is_multi_country')
        except ValueError:
            print("Error: Could not find is_multi_country column in Case003 results")
            return
        
        multi_country_sectors = []
        for row in case003_results:
            if row[case003_multi_country_idx] == 'Y':
                multi_country_sectors.append(row[case003_postcode_idx])
        
        print(f"Found {len(multi_country_sectors)} multi-country sectors from Case003: {multi_country_sectors}")
        
        if not multi_country_sectors:
            print("No multi-country sectors found. Cascade stops here.")
            return
        
        # Step 4: Execute Case004 with filtered multi-country sectors
        print(f"\n=== STEP 4: Case004 (Postcodes) ===")
        case004 = Case004Query()
        case004_columns, case004_results = case004.get_results_filtered_by_sectors_with_columns(multi_country_sectors)
        
        print_results("case004_filtered", case004_columns, case004_results)
        
        if not case004_results:
            print("No results from Case004. Cannot proceed to Case005.")
            return
        
        # Extract multi-country postcodes from Case004
        print("\n--- Analyzing Case004 Results ---")
        
        try:
            case004_postcode_idx = case004_columns.index('postcode')
        except ValueError:
            try:
                case004_postcode_idx = case004_columns.index('POSTCODE')
            except ValueError:
                print("Error: Could not find POSTCODE column in Case004 results")
                return
        
        try:
            case004_multi_country_idx = case004_columns.index('is_multi_country')
        except ValueError:
            print("Error: Could not find is_multi_country column in Case004 results")
            return
        
        multi_country_postcodes = []
        for row in case004_results:
            if row[case004_multi_country_idx] == 'Y':
                multi_country_postcodes.append(row[case004_postcode_idx])
        
        print(f"Found {len(multi_country_postcodes)} multi-country postcodes from Case004: {multi_country_postcodes}")
        
        if not multi_country_postcodes:
            print("No multi-country postcodes found. Cascade stops here.")
            return
        
        # Step 5: Execute Case005 with filtered multi-country postcodes
        print(f"\n=== STEP 5: Case005 (Properties) ===")
        case005 = Case005Query()
        case005_columns, case005_results = case005.get_results_filtered_by_postcodes_with_columns(multi_country_postcodes)
        
        print_results("case005_filtered", case005_columns, case005_results)
        
        # Final Summary
        print("\n=== Ultimate 5-Level Cascade Summary ===")
        print(f"Case001 total results: {len(case001_results)}")
        print(f"Multi-country areas found: {len(multi_country_areas)}")
        print(f"Case002 filtered results: {len(case002_results)}")
        print(f"Multi-country districts found: {len(multi_country_districts)}")
        print(f"Case003 filtered results: {len(case003_results)}")
        print(f"Multi-country sectors found: {len(multi_country_sectors)}")
        print(f"Case004 filtered results: {len(case004_results)}")
        print(f"Multi-country postcodes found: {len(multi_country_postcodes)}")
        print(f"Case005 filtered results: {len(case005_results)}")
        
        # Show the cascading filter effect
        print(f"\nUltimate Cascading Filter Effect:")
        print(f"  Areas (Case001): {len(case001_results)} → {len(multi_country_areas)} multi-country")
        print(f"  Districts (Case002): {len(case002_results)} → {len(multi_country_districts)} multi-country")
        print(f"  Sectors (Case003): {len(case003_results)} → {len(multi_country_sectors)} multi-country")
        print(f"  Postcodes (Case004): {len(case004_results)} → {len(multi_country_postcodes)} multi-country")
        print(f"  Properties (Case005): {len(case005_results)} total individual properties")
        
    except Exception as e:
        print(f"Error in ultimate cascade query execution: {e}")
        import traceback
        traceback.print_exc()


def run_ultimate_cascade_data_only():
    """
    Ultimate cascade that outputs only raw data rows, no headers or debug info.
    Suitable for data ingestion into other systems.
    """
    import sys
    from io import StringIO
    
    from python.cases.case001 import Case001Query
    from python.cases.case002 import Case002Query
    from python.cases.case003 import Case003Query
    from python.cases.case004 import Case004Query
    from python.cases.case005 import Case005Query
    
    try:
        # Temporarily redirect stdout to suppress debug messages
        old_stdout = sys.stdout
        sys.stdout = StringIO()
        
        # Step 1: Execute Case001
        case001 = Case001Query()
        case001_columns, case001_results = case001.get_results_with_columns()
        
        if not case001_results:
            sys.stdout = old_stdout
            return
        
        # Extract multi-country areas from Case001
        try:
            postcode_idx = case001_columns.index('postcode')
        except ValueError:
            try:
                postcode_idx = case001_columns.index('POSTCODE')
            except ValueError:
                sys.stdout = old_stdout
                return
        
        try:
            multi_country_idx = case001_columns.index('is_multi_country')
        except ValueError:
            sys.stdout = old_stdout
            return
        
        multi_country_areas = []
        for row in case001_results:
            if row[multi_country_idx] == 'Y':
                multi_country_areas.append(row[postcode_idx])
        
        if not multi_country_areas:
            sys.stdout = old_stdout
            return
        
        # Step 2: Execute Case002 with filtered areas
        case002 = Case002Query()
        case002_columns, case002_results = case002.get_results_filtered_by_areas_with_columns(multi_country_areas)
        
        if not case002_results:
            sys.stdout = old_stdout
            return
        
        # Extract multi-country districts from Case002
        try:
            case002_postcode_idx = case002_columns.index('postcode')
        except ValueError:
            try:
                case002_postcode_idx = case002_columns.index('POSTCODE')
            except ValueError:
                sys.stdout = old_stdout
                return
        
        try:
            case002_multi_country_idx = case002_columns.index('is_multi_country')
        except ValueError:
            sys.stdout = old_stdout
            return
        
        multi_country_districts = []
        for row in case002_results:
            if row[case002_multi_country_idx] == 'Y':
                multi_country_districts.append(row[case002_postcode_idx])
        
        if not multi_country_districts:
            sys.stdout = old_stdout
            return
        
        # Step 3: Execute Case003 with filtered districts
        case003 = Case003Query()
        case003_columns, case003_results = case003.get_results_filtered_by_districts_with_columns(multi_country_districts)
        
        if not case003_results:
            sys.stdout = old_stdout
            return
        
        # Extract multi-country sectors from Case003
        try:
            case003_postcode_idx = case003_columns.index('postcode')
        except ValueError:
            try:
                case003_postcode_idx = case003_columns.index('POSTCODE')
            except ValueError:
                sys.stdout = old_stdout
                return
        
        try:
            case003_multi_country_idx = case003_columns.index('is_multi_country')
        except ValueError:
            sys.stdout = old_stdout
            return
        
        multi_country_sectors = []
        for row in case003_results:
            if row[case003_multi_country_idx] == 'Y':
                multi_country_sectors.append(row[case003_postcode_idx])
        
        if not multi_country_sectors:
            sys.stdout = old_stdout
            return
        
        # Step 4: Execute Case004 with filtered multi-country sectors
        case004 = Case004Query()
        case004_columns, case004_results = case004.get_results_filtered_by_sectors_with_columns(multi_country_sectors)
        
        if not case004_results:
            sys.stdout = old_stdout
            return
        
        # Extract multi-country postcodes from Case004
        try:
            case004_postcode_idx = case004_columns.index('postcode')
        except ValueError:
            try:
                case004_postcode_idx = case004_columns.index('POSTCODE')
            except ValueError:
                sys.stdout = old_stdout
                return
        
        try:
            case004_multi_country_idx = case004_columns.index('is_multi_country')
        except ValueError:
            sys.stdout = old_stdout
            return
        
        multi_country_postcodes = []
        for row in case004_results:
            if row[case004_multi_country_idx] == 'Y':
                multi_country_postcodes.append(row[case004_postcode_idx])
        
        if not multi_country_postcodes:
            sys.stdout = old_stdout
            return
        
        # Step 5: Execute Case005 with filtered multi-country postcodes
        case005 = Case005Query()
        case005_columns, case005_results = case005.get_results_filtered_by_postcodes_with_columns(multi_country_postcodes)
        
        # Restore stdout for data output
        sys.stdout = old_stdout
        
        # Output all results in sequence - data only, no headers
        # Case001 results
        for row in case001_results:
            print('\t'.join(str(item) if item is not None else '' for item in row))
        
        # Case002 results
        for row in case002_results:
            print('\t'.join(str(item) if item is not None else '' for item in row))
        
        # Case003 results
        for row in case003_results:
            print('\t'.join(str(item) if item is not None else '' for item in row))
        
        # Case004 results
        for row in case004_results:
            print('\t'.join(str(item) if item is not None else '' for item in row))
        
        # Case005 results
        for row in case005_results:
            print('\t'.join(str(item) if item is not None else '' for item in row))
        
    except Exception as e:
        # Restore stdout in case of error
        sys.stdout = old_stdout


def test_chained_logic_dry_run():
    """
    Test the chained query logic without database execution.
    Useful for validating the business logic flow.
    """
    print("=== Testing Chained Query Logic (Dry Run) ===")
    
    # Simulate Case001 results
    mock_case001_columns = ['usecase', 'postcode', 'is_multi_country']
    mock_case001_results = [
        ('0000001', 'AB10', 'Y'),
        ('0000001', 'AB11', 'N'),
        ('0000001', 'AB12', 'Y'),
        ('0000001', 'AB13', 'N'),
        ('0000001', 'AB14', 'Y'),
    ]
    
    print("Mock Case001 Results:")
    print_results("case001_mock", mock_case001_columns, mock_case001_results)
    
    # Extract multi-country areas
    postcode_idx = mock_case001_columns.index('postcode')
    multi_country_idx = mock_case001_columns.index('is_multi_country')
    
    multi_country_areas = []
    for row in mock_case001_results:
        if row[multi_country_idx] == 'Y':
            multi_country_areas.append(row[postcode_idx])
    
    print(f"\nExtracted multi-country areas: {multi_country_areas}")
    print(f"These would be passed to Case002 as filter parameters.")
    
    print("\n=== Dry Run Complete ===")


def test_cascade_logic_dry_run():
    """
    Test the full cascade logic without database execution.
    Useful for validating the complete pipeline flow.
    """
    print("=== Testing Full Cascade Logic (Dry Run) ===")
    
    # Simulate Case001 results
    mock_case001_columns = ['usecase', 'postcode', 'is_multi_country']
    mock_case001_results = [
        ('0000001', 'AB', 'N'),
        ('0000001', 'DG', 'Y'),
        ('0000001', 'IV', 'N'),
        ('0000001', 'TD', 'Y'),
    ]
    
    print("Mock Case001 Results:")
    print_results("case001_mock", mock_case001_columns, mock_case001_results)
    
    # Extract multi-country areas
    postcode_idx = mock_case001_columns.index('postcode')
    multi_country_idx = mock_case001_columns.index('is_multi_country')
    
    multi_country_areas = []
    for row in mock_case001_results:
        if row[multi_country_idx] == 'Y':
            multi_country_areas.append(row[postcode_idx])
    
    print(f"\nExtracted multi-country areas: {multi_country_areas}")
    
    # Simulate Case002 results (filtered by areas)
    mock_case002_columns = ['usecase', 'postcode', 'is_multi_country']
    mock_case002_results = [
        ('0000002', 'DG14', 'Y'),
        ('0000002', 'DG15', 'N'),
        ('0000002', 'TD1', 'N'),
        ('0000002', 'TD5', 'Y'),
    ]
    
    print(f"\nMock Case002 Results (filtered by areas {multi_country_areas}):")
    print_results("case002_mock", mock_case002_columns, mock_case002_results)
    
    # Extract multi-country districts
    multi_country_districts = []
    for row in mock_case002_results:
        if row[multi_country_idx] == 'Y':
            multi_country_districts.append(row[postcode_idx])
    
    print(f"\nExtracted multi-country districts: {multi_country_districts}")
    
    # Simulate Case003 results (filtered by districts)
    mock_case003_columns = ['usecase', 'postcode', 'is_multi_country']
    mock_case003_results = [
        ('0000003', 'DG14 1AA', 'N'),
        ('0000003', 'DG14 1AB', 'Y'),
        ('0000003', 'TD5 7XY', 'Y'),
        ('0000003', 'TD5 7XZ', 'N'),
    ]
    
    print(f"\nMock Case003 Results (filtered by districts {multi_country_districts}):")
    print_results("case003_mock", mock_case003_columns, mock_case003_results)
    
    # Summary
    print("\n=== Dry Run Cascade Summary ===")
    print(f"Case001: {len(mock_case001_results)} → {len(multi_country_areas)} multi-country areas")
    print(f"Case002: {len(mock_case002_results)} → {len(multi_country_districts)} multi-country districts")
    print(f"Case003: {len(mock_case003_results)} total sectors")
    print("\n=== Dry Run Complete ===")


if __name__ == '__main__':
    import sys
    
    # Handle command line arguments
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        
        if arg == "--complete-cascade":
            # Run the complete 4-level cascade (Case001 → Case002 → Case003 → Case004)
            run_complete_cascade_queries()
        elif arg == "--ultimate-cascade":
            # Run the ultimate 5-level cascade (Case001 → Case002 → Case003 → Case004 → Case005)
            run_ultimate_cascade_queries()
        elif arg == "--data-only":
            # Run the ultimate cascade and output only raw data rows (no headers, no debug info)
            run_ultimate_cascade_data_only()
        elif arg == "--full-cascade":
            # Run the 3-level cascade (Case001 → Case002 → Case003)
            run_full_cascade_queries()
        elif arg == "--chained":
            # Run the two-step chain (Case001 → Case002)
            run_chained_queries()
        elif arg.startswith("--case"):
            # Run individual case (e.g., --case001, --case002, etc.)
            case_name = arg[2:]  # Remove the "--" prefix
            run_single_case(case_name)
        elif arg == "--all":
            # Run all cases independently
            main()
        elif arg == "--dry-run":
            # Run the dry run test
            test_chained_logic_dry_run()
        elif arg == "--help":
            print("Usage: python run_queries.py [option]")
            print("Options:")
            print("  --ultimate-cascade    Run 5-level cascade (Areas → Districts → Sectors → Postcodes → Properties)")
            print("  --data-only           Run 5-level cascade and output only raw data rows (no headers)")
            print("  --complete-cascade    Run 4-level cascade (Areas → Districts → Sectors → Postcodes)")
            print("  --full-cascade        Run 3-level cascade (Areas → Districts → Sectors)")
            print("  --chained             Run 2-level cascade (Areas → Districts)")
            print("  --case001             Run Case001 only")
            print("  --case002             Run Case002 only")
            print("  --case003             Run Case003 only")
            print("  --case004             Run Case004 only")
            print("  --case005             Run Case005 only")
            print("  --all                 Run all cases independently")
            print("  --dry-run             Run dry run test")
            print("  --help                Show this help message")
            sys.exit(0)
        else:
            print(f"Unknown argument: {arg}")
            print("Use --help to see available options.")
            sys.exit(1)
    else:
        # Default: Run the complete 4-level cascade
        run_complete_cascade_queries()

