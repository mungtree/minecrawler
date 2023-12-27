import asyncio
import time
import uuid

from scan.mcfinder import MCFinder
from scan.masscan import MasScanner
from scan.scanner import Scanner
from heartbeat.heartbeat import HearbeatHandler 



from models import models

async def crawler_main():
    while True:
        pmsg = 'hello'
        print(pmsg)
        time.sleep(1)


async def main():
    scanner_uuid = str(uuid.uuid4())
    mcfinder = MCFinder()
    masscan = MasScanner()
    
    scanner = Scanner(scanner_uuid, masscan, mcfinder)
    handler = HearbeatHandler(scanner)
    asyncio.create_task(handler.run())


    while True:
        await asyncio.sleep(5)
    
asyncio.run(main())