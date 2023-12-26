import threading
import asyncio
import time

from scan.mcfinder import MC_Finder
from scan import masscan
from server import server
from server.state import SharedState



from models import models

async def crawler_main(state: SharedState):
    while True:
        pmsg = state.get('pmsg')
        print(pmsg)
        time.sleep(1)


async def main():
    # Use shared state to read variables between Flask and Scanner
    state = SharedState()

    # scanner = masscan.MasScanner()
    # scanner.start()
    # time.sleep(3)
    # scanner.stop()


    server.start_server(state)
    await crawler_main(state)

asyncio.run(main())