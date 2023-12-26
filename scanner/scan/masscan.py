from settings import MassScanSettings, ENV_VARS
import os, signal, shutil, subprocess
import time
import psutil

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
    cmd2 = subprocess.Popen(cmd, shell=True, stdin=cmd1.stdout, stdout=subprocess.PIPE)
    return cmd2


class MasScanner():
    scan_cmd: subprocess.Popen | None

    def __init__(self):
        self.scan_cmd = None
        remove_seen() # No longer need this seen file
        
    def start(self):
        # print(MassScanSettings.SCAN_CMD)
        self.scan_cmd = sudo_cmd(MassScanSettings.SCAN_CMD)

    def stop(self) -> int:
        if self.scan_cmd is None:
            return -1
        for proc in psutil.process_iter():
            # check whether the process name matches
            if 'masscan' in proc.name():
                print("\n\nPROCESS FOUND: " + proc.name())
                print(f"Killing: {proc.pid}")
                sudo_cmd(f'sudo kill -2 {proc.pid}')


        




    