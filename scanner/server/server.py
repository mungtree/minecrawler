from flask import Flask
from .state import SharedState
import threading

app = Flask(__name__)

def webserver(state):
    app.config['STATE'] = state
    init_state(state)
    app.run(host='0.0.0.0', use_reloader=False, debug=True)

def start_server(state):
    web_thread = threading.Thread(target=webserver, args=(state,))
    web_thread.start()



def init_state(state: SharedState):
    state.set('pmsg', 'hello')


@app.route('/ping')
def ping():
    return "Online"

@app.route('/msg/<msg>')
def set_msg(msg: str):
    state: SharedState = app.config['STATE']
    state.set('pmsg', msg)
    return f"OK - {msg}"
