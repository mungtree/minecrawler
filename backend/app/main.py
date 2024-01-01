from flask import Flask
from app.set_timeout import Timeout
from app.db import db
from app.internal.constants import DBNAME, DBNAME_NEXTJS, USER_NAME, CONNECTION, PASSWORD
from app.internal.helpers.client_errors import method_not_allowed, not_found
from flask_migrate import Migrate
from google.cloud.sql.connector import Connector, IPTypes
from flask_cors import CORS
from app.db import mutations, queries
from app.db.schemas.Scanner import ScannerModel
from app import routes
import sqlalchemy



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

def getnextjsconn():
    with Connector() as connector:
        conn = connector.connect(
            CONNECTION,
            "pymysql",
            user=USER_NAME,
            password=PASSWORD,
            db=DBNAME_NEXTJS,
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

app.config['SQLALCHEMY_BINDS'] = {
    "nextjs": {
        "url": "mysql+pymysql://", 
        "creator": getnextjsconn
    }
}


db.init_app(app)

Migrate(app, db)

with app.app_context():
    mutations.ScannerObj.clear_scanner_objs()

app.url_map.strict_slashes = False


def exit_server():
    import os
    print("[debug] Exiting Server (inactive)")
    os._exit(4)
reset_timeout = Timeout(6000, exit_server)
reset_timeout.start()

@app.before_request
def gate_check():
    reset_timeout.restart()

app.register_error_handler(404, not_found)
app.register_error_handler(405, method_not_allowed)
app.register_blueprint(routes.root.blueprint)
app.register_blueprint(routes.apikey.blueprint)
app.register_blueprint(routes.scanner.blueprint)
app.register_blueprint(routes.heartbeat.blueprint)
