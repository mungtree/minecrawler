from flask import Blueprint
from app.db import mutations
from app.internal.helpers.json_response import json_response

apikey_blueprint = Blueprint('apikey', __name__)

@apikey_blueprint.route('/create/<admin>')
def create_key(admin: bool):
    key = mutations.ApiKey.create_key(admin)
    return json_response(
        {
            "key": key,
            "admin": admin
        }
    )

    
