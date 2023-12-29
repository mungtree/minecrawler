from typing import List
from flask import Blueprint, request, json, jsonify
from app.db import mutations, queries, schemas
from app.db.schemas.IP import IP
from app.middleware.auth import apikey_auth

blueprint = Blueprint('main', __name__)

@blueprint.route("/")
def main():
    return "Hello!"

@blueprint.route("/get")
@apikey_auth(0)
def getIPs():
    return queries.IP.get_top_servers(5)
