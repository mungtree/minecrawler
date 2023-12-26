import requests
import asyncio
import uuid
from settings import ENV_VARS

async def heartbeat_main():
    while True:
        await asyncio.sleep(5)
        requests.get()
        pass

class HearbeatHandler():
    conn: str
    identifier: str

    def __init__(self):
        self.conn = f"{ENV_VARS.BACKEND_IP}:{ENV_VARS.BACKEND_PORT}/"
        self.identifier = str(uuid.uuid4())

    async def run(self):
        while True:
            await asyncio.sleep(5)
