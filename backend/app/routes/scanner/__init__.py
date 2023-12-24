from typing import List
from flask import Blueprint, request, json, jsonify
from app.db import mutations, queries, schemas
from app.db.schemas.IP import IP
from app.middleware import apikey_adminauth
blueprint = Blueprint('scanner', __name__)

@blueprint.route('/scanner/add', methods=['POST'])
@apikey_adminauth
def scanner_add():
    data = request.json
    if 'IP' not in data:
        return jsonify({'error': 'IP is a required field'}, 400)
    ip = IP(**data)
    return mutations.IP.add_ip_obj(ip)

