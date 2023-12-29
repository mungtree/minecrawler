from typing import List, Dict
import uuid
from functools import wraps
from flask import g, request
from app.internal.helpers.json_response import json_response
from app.db.queries import ApiKeyQuery
from app.db.schemas.ApiKey import ApiKeyInstance
from app.db import queries

__INVALID_KEY = "Invalid API Key"
__NEED_KEY = "Please specify API Key"
__NOT_ADMIN = "API Key not authorized"



def apikey_auth(admin_level: int = 3):
    def _apikey_adminauth(fn):
        @wraps(fn)
        def decorated(*args, **kwargs):
            apikey = request.args.get('apikey')        
            if apikey is None:
                return json_response({ "error": __NEED_KEY }, 400)
            
            key = ApiKeyQuery.get_key(apikey)

            if key is None:
                return json_response({ "error": __INVALID_KEY }, 401)
            
            if key.admin < admin_level:
                return json_response({ "error": __NOT_ADMIN}, 403)
            return fn(*args, **kwargs) 
        return decorated
    return _apikey_adminauth
    
