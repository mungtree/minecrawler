import asyncio
import time
import uuid

from scan.mcfinder import MCFinder
from scan.masscan import MasScanner
from scan.scanner import Scanner
from scan.rescanner import MCRescanner
from heartbeat.heartbeat import HearbeatHandler 
from settings import ENV_VARS

from models import models

async def crawler_main():
    while True:
        pmsg = 'hello'
        print(pmsg)
        time.sleep(1)


async def main():
    scanner_uuid = ENV_VARS.SCANNER_UUID
    mcfinder = MCFinder()
    masscan = MasScanner()
    mc_rescanner = MCRescanner()    


    scanner = Scanner(scanner_uuid, masscan, mcfinder)
    handler = HearbeatHandler(scanner)
    await handler.run()
    
asyncio.run(main())