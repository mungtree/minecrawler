from flask import Flask
from app.set_timeout import Timeout
from app.db import db
from app.internal.constants import DBNAME, USER_NAME, CONNECTION, PASSWORD
from app.internal.helpers.client_errors import method_not_allowed, not_found
from flask_migrate import Migrate
from google.cloud.sql.connector import Connector, IPTypes
from flask_cors import CORS
from app.db import mutations, queries
from app import routes



# Python Connector database connection function
def getconn():
    with Connector() as connector:
        conn = connector.connect(
            CONNECTION,
            "pymysql",
            user=USER_NAME,
            password=PASSWORD,
            db=DBNAME,
            ip_type= IPTypes.PUBLIC
        )
        return conn
    
app = Flask(__name__)  # noqa: F811
CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})

# configuration
app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://"
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    "creator": getconn
}

db.init_app(app)
Migrate(app, db)

app.url_map.strict_slashes = False

def exit_server():
    import os

    print("[debug] Exiting Server (inactive)")
    os._exit(4)

@app.route("/")
def main():
    res = queries.IP.get_server_by_ip_and_port('10.0.0.2', 8888)
    return res.as_json

@app.route("/add/<ip>")
def addIP(ip):
    print(f"Attempting to add IP: {ip}")
    return mutations.IP.add_ip(ip)

@app.route("/get")
def getIPs():
    return queries.IP.get_top_servers(5)

    
reset_timeout = Timeout(6000, exit_server)
reset_timeout.start()

@app.before_request
def gate_check():
    reset_timeout.restart()
    pass


app.register_error_handler(404, not_found)
app.register_error_handler(405, method_not_allowed)
app.register_blueprint(routes.apikey.blueprint)
app.register_blueprint(routes.scanner.blueprint)
