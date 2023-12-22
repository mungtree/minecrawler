from set_env import setup_env
from app.db.queries.IP import get_server_by_ip_and_port

setup_env()

from app.main import app as core_app  # noqa: E402

def run_coreserver():
    #core_app.run(host="0.0.0.0", debug=True, port=8080, ssl_context='adhoc')
    core_app.run(debug=True, port=5050)
    res = get_server_by_ip_and_port('10.0.0.2', 8888)
    print(res.as_json)
    

if __name__ == "__main__":
    run_coreserver()