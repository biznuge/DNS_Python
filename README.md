# DNS Python Query Architecture

This document describes the modular query architecture for the DNS Python project.

## Structure

```
sql/
├── case001.sql                 # Area-based postcode analysis
├── case002.sql                 # District-based postcode analysis  
├── case002_parameterized.sql   # District analysis filtered by areas
├── case003.sql                 # Sector-based postcode analysis
├── case003_parameterized.sql   # Sector analysis filtered by districts
├── case004.sql                 # Postcode-based analysis
├── case004_parameterized.sql   # Postcode analysis filtered by sectors
├── case005.sql                 # Property-based analysis
└── case005_parameterized.sql   # Property analysis filtered by postcodes

python/                         # Python query modules
├── __init__.py                 # Package initialization
├── base_query.py               # Abstract base class for all queries
├── query_manager.py            # Query manager for handling multiple cases
├── examples.py                 # Example usage script
└── cases/                      # Individual case modules
    ├── __init__.py             # Cases package initialization
    ├── case001.py              # Area-level analysis
    ├── case002.py              # District-level analysis
    ├── case003.py              # Sector-level analysis
    ├── case004.py              # Postcode-level analysis
    └── case005.py              # Property-level analysis

run_queries.py                  # Main script with cascade business logic
sample_data.csv                 # Sample test data
requirements.txt                # Python dependencies
README.md                       # This documentation
```

## Cascade Architecture

The system implements a **5-level cascading geographic analysis** where each case analyzes a finer geographic level and feeds its multi-country results to the next level:

### Geographic Hierarchy:
1. **Case001 (Areas)**: Analyzes broad geographic areas (e.g., DG, TD, AB)
2. **Case002 (Districts)**: Analyzes districts within multi-country areas (e.g., DG14, TD5)
3. **Case003 (Sectors)**: Analyzes sectors within multi-country districts (e.g., DG14 5)
4. **Case004 (Postcodes)**: Analyzes individual postcodes within multi-country sectors (e.g., DG14 5AJ)
5. **Case005 (Properties)**: Analyzes individual properties (UPRNs) within multi-country postcodes

### Multi-Country Detection:
Each level identifies geographic units that span multiple countries by:
- Grouping records by the geographic unit
- Counting distinct countries within each group
- Marking units with `is_multi_country = 'Y'` when country count > 1

### Cascading Logic:
- Each case **only processes results from multi-country units** identified in the previous case
- This creates a **progressive filtering effect**, focusing analysis on the most geographically complex areas
- The final result shows individual properties in postcodes that span country boundaries

### Example Flow:
```
Areas: DG (Scotland + England) → 
Districts: DG14 (Scotland + England) → 
Sectors: DG14 5 (Scotland + England) → 
Postcodes: DG14 5AJ (Scotland + England) → 
Properties: UPRN 10154 (Scotland), UPRN 19999 (England)
```

## Before we start

Install the postgres python deps (you might need to use pip instead of pip3 ;) )

> pip3 install --no-cache-dir -r requirements.txt


## Usage

### Running All Cases

```python
from python import QueryManager

# Initialize the query manager
query_manager = QueryManager()

# Execute all available cases
results = query_manager.execute_all_cases_with_columns()

# Results is a dictionary: {case_name: (column_names, rows)}
for case_name, (columns, rows) in results.items():
    print(f"Case {case_name}: {len(rows)} rows")
```

### Running a Single Case

```python
from python import Case001Query

# Create and execute a specific case
case001 = Case001Query()
results = case001.get_results()

# Or with column names
columns, results = case001.get_results_with_columns()
```

### Using the Query Manager for Single Cases

```python
from python import QueryManager

query_manager = QueryManager()

# Execute a specific case
results = query_manager.execute_case("case001")

# With column names
columns, results = query_manager.execute_case_with_columns("case001")
```

## Adding New Cases

To add a new query case (e.g., case003):

1. Create the SQL file: `sql/case003.sql`
2. Create the Python module: `python/cases/case003.py`
3. Update the QueryManager in `query_manager.py` to include the new case

### Example New Case Module

```python
# python/cases/case003.py
import os
from typing import List, Tuple, Any
from ..base_query import BaseQuery

class Case003Query(BaseQuery):
    """Query implementation for Case 003 - Description here."""
    
    def get_sql_file_path(self) -> str:
        return os.path.join(os.path.dirname(__file__), '..', '..', 'sql', 'case003.sql')
    
    def get_use_case_id(self) -> str:
        return "0000003"
    
    def get_results(self) -> List[Tuple[Any, ...]]:
        print("Executing Case 003 query...")
        results = self.execute_query()
        print(f"Case 003 returned {len(results)} rows.")
        return results
    
    def get_results_with_columns(self) -> Tuple[List[str], List[Tuple[Any, ...]]]:
        print("Executing Case 003 query...")
        column_names, results = self.execute_query_with_columns()
        print(f"Case 003 returned {len(results)} rows.")
        return column_names, results
```

Then update `query_manager.py`:

```python
# Add to imports
from .cases.case003 import Case003Query

# Add to query_cases dict in __init__
self.query_cases: Dict[str, Type[BaseQuery]] = {
    "case001": Case001Query,
    "case002": Case002Query,
    "case003": Case003Query,  # New case
}
```

## Database Configuration

The system uses environment variables for database configuration:

- `DB_HOST` (default: "localhost")
- `DB_PORT` (default: "5432")
- `DB_NAME` (default: "testdb")
- `DB_USER` (default: "postgres")
- `DB_PASSWORD` (default: "mysecretpassword")

## Error Handling

Each query module handles its own database connections and errors. The base class provides:

- Connection management
- SQL file reading
- Error handling for database operations
- Automatic connection cleanup

## Benefits of This Architecture

1. **Modularity**: Each case is self-contained
2. **Extensibility**: Easy to add new cases
3. **Clean Interface**: Simple method calls for query execution
4. **Error Isolation**: Problems in one case don't affect others
5. **Reusability**: Base class handles common functionality
6. **Type Safety**: Full type hints for better IDE support

## Chained Query Business Logic

The program now supports chained query execution where Case001 results feed into Case002:

### How it works:
1. **Execute Case001**: Get all area-based postcode analysis results
2. **Filter results**: Extract areas where `is_multi_country = 'Y'`
3. **Execute Case002**: Run district-based analysis filtered by the multi-country areas from step 2

### Usage:

```python
# Run the chained query business logic
from run import run_chained_queries
run_chained_queries()

# Or test the logic with mock data
from run import test_chained_logic_dry_run
test_chained_logic_dry_run()
```

### New SQL File:
- `sql/case002_parameterized.sql`: Modified version of case002 that accepts area filter parameters

### Enhanced Case002Query Methods:
- `get_results_filtered_by_areas(area_values)`: Execute Case002 filtered by specific areas
- `get_results_filtered_by_areas_with_columns(area_values)`: Same as above but returns column names too

## Testing the System

### Prerequisites

1. **Install Dependencies:**
   ```bash
   pip3 install --no-cache-dir -r requirements.txt
   ```

2. **Database Setup:**
   - Ensure PostgreSQL is running
   - Set environment variables for database connection (or use defaults)
   - Ensure the `address_data` table is populated with test data

3. **Verify Test Data:**
   The system expects specific test data including multi-country postcode `DG14 5AJ` that exists in both England (E) and Scotland (S).

### Available Test Commands

The system provides multiple testing options through the `run_queries.py` script:

#### 1. Ultimate 5-Level Cascade (Recommended)
Tests the complete pipeline from areas down to individual properties:

```bash
python3 run_queries.py --ultimate-cascade
```

**Expected Output:**
- **Case001**: Finds multi-country areas (DG, TD)
- **Case002**: Finds multi-country districts (DG14, TD5) 
- **Case003**: Finds multi-country sectors (DG14 5)
- **Case004**: Finds multi-country postcodes (DG14 5AJ)
- **Case005**: Finds individual properties (UPRNs 10154, 19999)

#### 2. Data-Only Output (For System Integration)
Generate clean data files with only raw result rows (no headers or debug messages):

```bash
python3 run_queries.py --data-only > output.txt
```

**Output Format:**
- **Tab-separated values** ready for ingestion into other systems
- **No headers, no debug messages, no formatting**
- **All 5 cases in sequence**: Case001 → Case002 → Case003 → Case004 → Case005
- **Pure data rows only** suitable for data pipelines and ETL processes

**Example output.txt content:**
```
0000001	AB	N	AB		
0000001	DG	Y	DG		
0000002	DG14	Y	DG	DG14	
0000003	DG14 5	Y	DG	DG14	DG14 5
0000004	DG14 5AJ	Y	DG	DG14	DG14 5	DG14 5AJ
0000005	10154	DG14 5AJ	Y	DG	DG14	DG14 5	DG14 5AJ	10154	S		
```

#### 3. Complete 4-Level Cascade
Tests the pipeline up to postcode level:

```bash
python3 run_queries.py --complete-cascade
```

#### 4. Individual Case Testing
Test specific cases independently:

```bash
# Test individual cases
python3 run_queries.py --case001
python3 run_queries.py --case002
python3 run_queries.py --case003
python3 run_queries.py --case004
python3 run_queries.py --case005

# Test all cases independently (no cascading)
python3 run_queries.py --all
```

#### 5. Partial Cascade Testing
Test shorter cascade chains:

```bash
# 3-level cascade (Areas → Districts → Sectors)
python3 run_queries.py --full-cascade

# 2-level cascade (Areas → Districts)
python3 run_queries.py --chained
```

#### 6. Dry Run Testing
Test the business logic without database execution:

```bash
python3 run_queries.py --dry-run
```

#### 7. Help
View all available options:

```bash
python3 run_queries.py --help
```

### Expected Results

#### Successful 5-Level Cascade:
```
=== Ultimate Cascading Filter Effect ===
  Areas (Case001): 4 → 2 multi-country
  Districts (Case002): 3 → 2 multi-country
  Sectors (Case003): 4 → 1 multi-country
  Postcodes (Case004): 10 → 1 multi-country
  Properties (Case005): 2 total individual properties
```

#### Key Test Verification Points:

1. **Case001**: Should identify `DG` and `TD` as multi-country areas
2. **Case002**: Should identify `DG14` and `TD5` as multi-country districts
3. **Case003**: Should identify `DG14 5` as the only multi-country sector
4. **Case004**: Should identify `DG14 5AJ` as the only multi-country postcode
5. **Case005**: Should return 2 properties (UPRNs 10154 and 19999) for postcode `DG14 5AJ`

### Troubleshooting

#### Common Issues:

1. **Database Connection Errors:**
   ```
   Connection Error: Could not connect to the database
   ```
   - Verify PostgreSQL is running
   - Check environment variables: `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`

2. **Missing Test Data:**
   ```
   No multi-country postcodes found. Cascade stops here.
   ```
   - Ensure `DG14 5AJ` exists in both England (E) and Scotland (S)
   - Run this SQL to verify: 
     ```sql
     SELECT postcode_locator, country, COUNT(*) 
     FROM address_data 
     WHERE postcode_locator = 'DG14 5AJ' 
     GROUP BY postcode_locator, country;
     ```

3. **Case005 Returns No Results:**
   - Verify Case004 identified at least one multi-country postcode
   - Check that the identified postcodes exist in the database

### Performance Testing

For performance testing with larger datasets:

```bash
# Time the ultimate cascade
time python3 run_queries.py --ultimate-cascade

# Profile specific cases
python3 -m cProfile run_queries.py --case005
```

### Integration Testing

To test the complete system integration:

1. **Database Integration:**
   ```bash
   python3 run_queries.py --ultimate-cascade > test_output.txt
   ```

2. **Clean Data Export:**
   ```bash
   # Generate clean data file for system integration
   python3 run_queries.py --data-only > clean_data.txt
   ```

3. **Verify Output:**
   - Check that all 5 cases execute successfully
   - Verify the cascading filter effect reduces results at each level
   - Confirm Case005 returns individual property records
   - Validate clean data export contains only tab-separated values

4. **Data Validation:**
   ```python
   # Python script to validate results
   from python.cases.case005 import Case005Query
   
   case005 = Case005Query()
   columns, results = case005.get_results_with_columns()
   
   # Verify each property has required fields
   for row in results:
       assert row[1]  # UPRN should not be None
       assert row[2]  # Postcode should not be None
       assert row[3] in ['Y', 'N']  # is_multi_country should be Y or N
   ```

### Continuous Integration

For CI/CD pipelines, use:

```bash
# Quick validation test
python3 run_queries.py --dry-run

# Full system test
python3 run_queries.py --ultimate-cascade && echo "All tests passed"

# Generate clean data export for downstream systems
python3 run_queries.py --data-only > production_data.txt
```
