import requests
import asyncio
import json
import uuid

from settings import ENV_VARS
from scan.scanner import Scanner, ScannerTask, TaskType


class HearbeatHandler():
    conn: str
    hb_url: str
    identifier: str
    scanner: Scanner
    def __init__(self, scanner: Scanner):
        self.conn = f"{ENV_VARS.BACKEND_IP}:{ENV_VARS.BACKEND_PORT}/"
        self.hb_url = self.conn + 'heartbeat'
        self.identifier = str(uuid.uuid4())
        self.scanner = scanner



    async def run(self):
        self.scanner.set_task(ScannerTask(TaskType.MASSCAN, {'duration': 5}))
        
        while not self.scanner.is_complete():
            print("Idling...")
            print(self.scanner)
            await asyncio.sleep(2)
        print("Task Done!")
        print(self.scanner)


    async def send_heartbeat_msg(self):
        url = self.hb_url
        headers = {'Content-type': 'application/json', 'Accept': 'application/json'}
        data = self.scanner.get_heartbeat()
        req = requests.post(url, data=json.dumps(data), headers=headers)
