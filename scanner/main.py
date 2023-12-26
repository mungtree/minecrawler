import threading
import asyncio
import time

from scan.mcfinder import MC_Finder
from scan import masscan
from heartbeat.heartbeat import HearbeatHandler 




from models import models

async def crawler_main():
    while True:
        pmsg = 'helo'
        print(pmsg)
        time.sleep(1)


async def main():
    # Use shared state to read variables between Flask and Scanner
    handler = HearbeatHandler()
    asyncio.create_task(handler.run())
    while True:
        await asyncio.sleep(5)
    # scanner = masscan.MasScanner()
    # scanner.start()
    # time.sleep(3)
    # scanner.stop()

asyncio.run(main())