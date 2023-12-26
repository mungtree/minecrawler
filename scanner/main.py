from scan.scanner import MC_Finder
from models import models
import asyncio
import time

async def main():
    mcfinder = MC_Finder()
    finder_task = asyncio.create_task(mcfinder.run())
    
asyncio.run(main())
