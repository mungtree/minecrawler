from typing import List
from app.internal.helpers.guard import guard
from ..schemas.ApiKey import ApiKey

def get_all_keys() -> List[ApiKey]:
    MAX_KEYS = 100
    res = ApiKey.query.limit(MAX_KEYS)
    return res