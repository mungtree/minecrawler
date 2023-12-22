from typing import List, Tuple
from time import sleep
import minestat
from multiprocessing.dummy import Pool as ThreadPool
import atexit

# global vars
THREADS = 1000
SEEN_FILE = 'seen.txt'
SERVERS_FILE = 'servers.txt'
SCAN_FILE = 'scan.txt'
TIMEOUT = 5
found_servers = []
found = 0
scan_list = []
seen = set()
new_seen = []


def load_files():
    open(SEEN_FILE, 'a+').close()
    open(SERVERS_FILE, 'a+').close()
    open(SCAN_FILE, 'a+').close()
        
    # create seen and servers
    with open(SEEN_FILE, 'r') as file:
        for line in file:
            seen.add(line.strip())
    with open(SCAN_FILE, 'r') as file:
        for line in file:
            if line.startswith('#'):
                continue
            spl = line.split(' ')
            port = spl[2]
            ip = spl[3]
            if ip.strip() in seen:
                continue
            scan_list.append((ip, port))
    
def save_new_data():
    global new_seen
    global found_servers
    try:
        if len(new_seen) > 0:
            with open(SEEN_FILE, 'a+') as fseen:
                fseen.writelines(new_seen)
                new_seen = []
        if len(found_servers) > 0:
            with open(SERVERS_FILE, 'a+') as fserver:
                fserver.writelines(found_servers)
                found_servers = []
    except:
        print("Error Saving New Data")
        return


def scan_ip(target):
    global found
    global new_seen
    global found_servers
    new_seen.append(target[0] + '\n')
    try:
        ms = minestat.MineStat(address=target[0], port=int(target[1]), timeout=TIMEOUT, query_protocol=minestat.SlpProtocols.ALL)
    except:
        return
    res = ""
    if ms.online:
        res += (f"{target[0]}\t")
        res += ('((%s))\t%s/%s\t' % (ms.version, ms.current_players, ms.max_players))
        res += ('%s\t' % ms.slp_protocol)
        #res.append('\tMOTD: %s\n' % ms.motd)
        res += ('%sms\n' % ms.latency)
        if ms.current_players != 0:
            print(res)
        found_servers.append(res)
        found += 1

def batch_runner(pool, targets: List[Tuple[str, int]]):
    for i in range(0, len(targets), THREADS):
        print(f'Batch: {i}-{i+THREADS}')
        pool.map(scan_ip, targets[i:i+THREADS])
        save_new_data()


def cleanup():
    pass

def run():
    print("Starting")
    load_files()
    # init threadpool
    pool = ThreadPool(THREADS)
    batch_runner(pool, scan_list)

    atexit.register(cleanup)
    print(f"Found {found} servers")
    print("Done!")

run()