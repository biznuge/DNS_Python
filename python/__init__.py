"""
Python query modules for DNS project.
Provides modular query execution for different case scenarios.
"""
from .base_query import BaseQuery
from .cases.case001 import Case001Query
from .cases.case002 import Case002Query
from .cases.case003 import Case003Query
from .cases.case004 import Case004Query
from .cases.case005 import Case005Query
from .query_manager import QueryManager

__all__ = [
    'BaseQuery',
    'Case001Query', 
    'Case002Query',
    'Case003Query',
    'Case004Query',
    'Case005Query',
    'QueryManager'
]
