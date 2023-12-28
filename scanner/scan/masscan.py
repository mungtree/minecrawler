import os, signal, shutil, subprocess
import time
import psutil
import asyncio

from settings import MassScanSettings, ENV_VARS
from .taskinterface import TaskInterface


# Generate a exclude list using the seen file
def generate_exclude_file():
        shutil.copyfile(MassScanSettings.BASE_EXCLUDE_FILE, MassScanSettings.GEN_EXCLUDE_FILE)
        new_seen = []
        with open(MassScanSettings.SEEN_FILE, 'r') as f:
            new_seen = f.readlines()
        with open(MassScanSettings.GEN_EXCLUDE_FILE, 'a+') as f:
              f.writelines(new_seen)

# Clear out the seen list and incorporate it into the base exclude file
def remove_seen():
    generate_exclude_file()
    shutil.copy(MassScanSettings.GEN_EXCLUDE_FILE, MassScanSettings.BASE_EXCLUDE_FILE)
    open(MassScanSettings.SEEN_FILE, 'w+').close()

def sudo_cmd(cmd) -> subprocess.Popen:
    cmd1 = subprocess.Popen(['echo',ENV_VARS.SUDO_PW], stdout=subprocess.PIPE)
    cmd2 = subprocess.Popen(cmd.split(' '), shell=False, stdin=cmd1.stdout, stdout=subprocess.PIPE)
    return cmd2


class MasScanner(TaskInterface):
    scan_cmd: subprocess.Popen | None
    start_time: int | None
    duration: int
    __is_complete: bool



    def __init__(self):
        self.scan_cmd = None
        remove_seen() # No longer need this seen file
        self.__is_complete = False


    def start(self, duration: int = 30):
        self.duration = duration
        print(MassScanSettings.SCAN_CMD)
        self.scan_cmd = sudo_cmd(MassScanSettings.SCAN_CMD)
        self.start_time = int(time.time())
        print("Starting Masscan")
        asyncio.create_task(self.poll())

    def stop(self):
        asyncio.create_task(self.__stop_task())
    
    async def __stop_task(self):
        if self.scan_cmd is None:
            return -1
        found_proc = None

        for proc in psutil.process_iter():
            # check whether the process name matches
            if 'masscan' in proc.name():
                print(f"Killing: {proc.pid}")
                sudo_cmd(f'sudo kill -2 {proc.pid}')
                found_proc = proc
        # Wait for masscan to exit
        timeout = 0
        while (found_proc is not None and found_proc.is_running() and timeout < 15):
            timeout += 1
            await asyncio.sleep(1)
        if timeout >= 25:
            sudo_cmd(f'sudo kill {found_proc.pid}')
        self.__is_complete = True

    async def poll(self):
        while self.start_time + self.duration > time.time():
            await asyncio.sleep(2)
            if self.scan_cmd.poll() is not None:
                break
        print("Stopping Masscan")
        self.stop()
    
    def is_complete(self) -> bool:
        return self.__is_complete

    def heartbeat(self) -> str:
        if self.__is_complete:
            return "Masscan - Complete"
        return "Masscan - [{0}/{1}]".format(int(time.time()) - self.start_time, self.duration)


    def __repr__(self):
        if self.__is_complete:
            return('''
                Masscan - Complete
                ''')
        return('''
               Masscan - In Progress [{0} / {1}]
               '''.format(int(time.time()) - self.start_time, self.duration))



        




    