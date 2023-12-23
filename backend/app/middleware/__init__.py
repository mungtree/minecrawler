from typing import List
import uuid
from functools import wraps
from flask import g, request
from app.internal.helpers.json_response import json_response
from app.db.queries import ApiKeyQuery
from app.db.schemas.ApiKey import ApiKey
from app.db import queries
INVALID_KEY = "Invalid API Key"
NEED_KEY = "Please specify API Key"
auth_map = None

def init_auth():
    global auth_map
    keys: List[ApiKey] = queries.ApiKeyQuery.get_all_keys()
    keys = [k.apikey for k in keys]
    auth_map = set(keys)

def apikey_auth(fn):
    @wraps(fn)
    def decorated(*args, **kwargs):
        global auth_map
        if auth_map is None:
            init_auth()

        key = None
        apikey = request.args.get('apikey')
        if apikey is None:
            return json_response({ "error": NEED_KEY }, 400)
        if apikey not in auth_map:
            return json_response({ "error": INVALID_KEY }, 400)
        return fn(*args, **kwargs)
    return decorated