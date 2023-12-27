import requests
from requests import Response
import asyncio
import json
import uuid
import time
from typing import Dict, Any
from settings import ENV_VARS
from scan.scanner import Scanner, ScannerTask, TaskType


class HearbeatHandler():
    conn: str
    hb_url: str
    identifier: str
    apikey: str
    scanner: Scanner
    def __init__(self, scanner: Scanner):
        self.conn = f"{ENV_VARS.BACKEND_IP}:{ENV_VARS.BACKEND_PORT}/"
        self.apikey = ENV_VARS.API_KEY
        self.hb_url = self.conn + 'heartbeat' + "?apikey=" + self.apikey
        self.identifier = str(uuid.uuid4())
        self.scanner = scanner



    async def run(self):
        while True:
            await self.send_heartbeat_msg()
            await asyncio.sleep(5)
            pass


    async def send_heartbeat_msg(self):
        url = self.hb_url
        headers = {'Content-type': 'application/json', 'Accept': 'application/json'}
        data = {
            'uuid': self.scanner.uuid,
            'timestamp': int(time.time()),
            'complete': self.scanner.is_complete(),
            'curr_task': self.scanner.curr_task_type().value,
            'previous_task': self.scanner.prev_task_type().value
        }
        req = requests.post(url, data=json.dumps(data), headers=headers)
        await self.handle_heartbeat_response(req)
    
    async def handle_heartbeat_response(self, response: Response):
        print(response.text)
        pass
