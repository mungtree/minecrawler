from typing import List, Dict
import uuid
from functools import wraps
from flask import g, request
from app.internal.helpers.json_response import json_response
from app.db.queries import ApiKeyQuery
from app.db.schemas.ApiKey import ApiKey
from app.db import queries

__INVALID_KEY = "Invalid API Key"
__NEED_KEY = "Please specify API Key"
__NOT_ADMIN = "API Key not authorized"


auth_map: Dict[str, ApiKey] | None = None

def init_auth():
    global auth_map
    auth_map = {}
    keys: List[ApiKey] = queries.ApiKeyQuery.get_all_keys()
    for key in keys:
        auth_map[key.apikey] = key

def apikey_auth(fn):
    @wraps(fn)
    def decorated(*args, **kwargs):
        global auth_map
        if auth_map is None:
            init_auth()

        apikey = request.args.get('apikey')
        if apikey is None:
            return json_response({ "error": __NEED_KEY }, 400)
        if apikey not in auth_map:
            return json_response({ "error": __INVALID_KEY }, 400)
        return fn(*args, **kwargs)
    return decorated

def apikey_adminauth(fn):
    @wraps(fn)
    def decorated(*args, **kwargs):
        global auth_map
        if auth_map is None:
            init_auth()
        apikey = request.args.get('apikey')        
        if apikey is None:
            return json_response({ "error": __NEED_KEY }, 400)
        if apikey not in auth_map:
            return json_response({ "error": __INVALID_KEY }, 401)
        key = auth_map[apikey]
        if not key.admin:
            return json_response({ "error": __NOT_ADMIN }, 403)
        return fn(*args, **kwargs) 
    return decorated