from typing import List
from flask import Blueprint, request, json, jsonify
from app.db import mutations, queries, schemas
from app.db.schemas.IP import IP
from app.middleware.auth import apikey_auth
blueprint = Blueprint('scanner', __name__)

@blueprint.route('/scanner/add', methods=['POST'])
@apikey_auth(1)
def scanner_add():
    # Query Parameters: apikey
    # Query Body: IP Object

    data = request.json
    if 'IP' not in data:
        return jsonify({'error': 'IP is a required field'}, 400)
    ip = IP(**data)
    return mutations.IP.add_ip_obj(ip)

@blueprint.route('/scanner/addmany', methods=['POST'])
@apikey_auth(1)
def scanner_addmany():
    # Query Parameters: apikey
    # Query Body: IP Object
    data = request.json
    if 'IPList' not in data:
        return jsonify({'error': 'IP is a required field'}, 400)
    ip_list = []
    for ip_data in data['IPList']:
        ip = IP(**ip_data)
        ip_list.append(ip)
    mutations.IP.addmany_ip_obj(ip_list)
    return jsonify({'message': f'{len(ip_list)} IPs processed successfully'}), 200

@blueprint.route('/scanner/get', methods=['GET'])
@apikey_auth(0)
def scanner_get():
    # Query Parameters: apikey, amt
    LIMIT = 100
    DEFAULT = 10

    amt = request.args.get('amt')
    if amt is None:
        amt = 10

    return queries.IP.get_top_servers(amt)


