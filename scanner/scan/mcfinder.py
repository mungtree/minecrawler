from typing import List, Dict, Tuple, Set
from time import sleep
from multiprocessing.pool import ThreadPool
import asyncio

import minestat

from settings import MCFindSettings
from models.models import ServerStat
from .taskinterface import TaskInterface

# Masscan Runner

# Minecraft Pinger
# Checks Scanned IPs for MC Info
class MCFinder(TaskInterface):
    scan_file: str
    seen_file: str
    result_file: str

    completed: int
    total: int
    
    targets: List[Tuple[str, int]]
    seen_ips: Set[str]

    found_servers: List[ServerStat]
    active_servers: List[ServerStat]

    current_found: List[str]
    current_seen: List[str]

    __stop_flag: bool
    __is_complete: bool

    def __init__(self, scan_file = None, seen_file = None, result_file = None):
        if scan_file is None:
            scan_file = MCFindSettings.SCAN_FILE
        if seen_file is None:
            seen_file = MCFindSettings.SEEN_FILE
        if result_file is None:
            result_file = MCFindSettings.RESULTS_FILE

        self.scan_file = scan_file
        self.seen_file = seen_file
        self.result_file = result_file
        self.init_files()

        self.seen_ips = set(self.read_seenfile())
        self.targets = self.read_scanfile()
        self.found_servers = []
        self.active_servers = []
        self.current_seen = []
        self.current_found = []

        self.total = len(self.targets)
        self.completed = 0

        self.__is_complete = False
        self.__stop_flag = False


    def init_files(self) -> None:
        open(self.scan_file, 'a+').close()
        open(self.seen_file, 'a+').close()
        open(self.result_file, 'a+').close()



    def read_scanfile(self) -> List[Tuple[str, int]]:
        result = []
        with open(self.scan_file, 'r') as file:
            for line in file:
                if line.startswith('#'):
                    continue
                spl = line.split(' ')
                port = spl[2]
                ip = spl[3].strip()

                if ip in self.seen_ips:
                    continue
                
                result.append((ip, port))
        return result

    def read_seenfile(self) -> List[str]:
        seen = []
        with open(self.seen_file, 'r') as file:
            for line in file:
                seen.append(line.strip())
        return seen
    
    async def run(self):
        pool = ThreadPool(MCFindSettings.THREADS)
        print("Beginning Scanner")
        for idx, result in enumerate(pool.imap_unordered(self.scan_ip, self.targets)):
            if (self.__stop_flag):
                break

            self.completed = idx
            if result is None:
                continue

            self.found_servers.append(result)
            self.current_found.append(str(result) + '\n')
            
            if idx != 0 and idx % MCFindSettings.CHUNK_SIZE == 0:
                self.file_dump()

            if result.online > 0:
                print(str(result))

            await asyncio.sleep(0) # Yield control

        self.file_dump()    # Dump out remaining into file
        self.__is_complete = True


    def file_dump(self):
        if len(self.current_found) > 0:
            with open(self.result_file, 'a+') as file:
                file.writelines(self.current_found)
                self.current_found.clear()
        if len(self.current_seen) > 0:
            with open(self.seen_file, 'a+') as file:
                file.writelines(self.current_seen)
                self.current_seen.clear()


    def scan_ip(self, target) -> ServerStat | None:
        if (self.__stop_flag):
            return None
        self.current_seen.append(target[0] + '\n')
        try:
            ms = minestat.MineStat(address=target[0], port=int(target[1]), 
                                   timeout=MCFindSettings.TIMEOUT, 
                                   query_protocol=MCFindSettings.SLP_PROTOCOL)
            if ms.online:
                version = ms.version.replace('(', '').replace(')', '')
                stat = ServerStat(target[0], target[1], version, ms.current_players, ms.max_players, ms.slp_protocol, ms.latency)
                return stat
        except:
            pass
        return None

    def start(self):
        # Instantiate a new MCFinder, do NOT reuse.
        if (self.__is_complete):
            return
        self.__stop_flag = False
        asyncio.create_task(self.run())

    def stop(self):
        self.__stop_flag = True
    
    def is_complete(self) -> bool:
        return self.__is_complete    
    
    def heartbeat(self) -> str:
        if self.is_complete():
            return f"Complete. Found: {len(self.current_found)} - Total: {len(self.targets)}"
        return f"In progress. Found: {len(self.current_found)} - Progress: {self.completed}/{len(self.targets)}"