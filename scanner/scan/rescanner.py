from typing import List, Dict
from settings import MCFindSettings
from multiprocessing.pool import ThreadPool
import asyncio

from models.models import ServerStat
from .taskinterface import TaskInterface



# Rescan results file
import minestat

# Just used for reading result
class MCRescanner(TaskInterface):
    result_file: str
    targets: List[str]
    completed: int
    total: int

    found_servers = List[ServerStat]
    __stop_flag: bool
    __is_complete: bool



    def __init__(self):
        self.result_file = MCFindSettings.RESULTS_FILE
        self.targets = []
        self.completed = 0
        self.found_servers = []
        
        self.read_resultfile()
        self.total = len(self.targets)
        self.__stop_flag = False
        self.__is_complete = False



    def read_resultfile(self):
        with open(self.result_file, 'r') as file:
            lines: List[str] = file.readlines()
            for line in lines:
                ip = line.split('\t')[0]
                self.targets.append(ip)
    
    async def run(self):
        pool = ThreadPool(MCFindSettings.THREADS)
        for idx, result in enumerate(pool.imap_unordered(self.scan_ip, self.targets)):
            result: ServerStat
            if (self.__stop_flag):
                break
            self.completed = idx
            if result is None:
                continue
            if result.online > 0:
                self.found_servers.append(result)
        
        for server in self.found_servers:
            print(server)
        self.dump_rescan_file()
        self.__is_complete = True

    def dump_rescan_file(self):
        with open(MCFindSettings.RESCAN_FILE, 'w+') as f:
            for serv in self.found_servers:
                f.write(str(serv) + '\n')


    def scan_ip(self, target) -> ServerStat | None:
        if (self.__stop_flag):
            return None
        try:
            ms = minestat.MineStat(address=target, port=25565, 
                                   timeout=MCFindSettings.TIMEOUT, 
                                   query_protocol=MCFindSettings.SLP_PROTOCOL)
            if ms.online:
                version = ms.version.replace('(', '').replace(')', '').strip().replace('\n', '')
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
            return f"Complete. Found: {len(self.found_servers)} - Total: {len(self.targets)}"
        return f"In progress. Found: {len(self.found_servers)} - Progress: {self.completed}/{len(self.targets)}"
