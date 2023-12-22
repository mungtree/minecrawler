from time import sleep
import minestat
from multiprocessing.dummy import Pool as ThreadPool
import atexit
from backend.main import run_coreserver # runs the backend commections

# global vars
THREADS = 1000
SEEN_FILE = 'seen.txt'
SERVERS_FILE = 'servers.txt'
SCAN_FILE = 'scan.txt'
TIMEOUT = 5

def create_files():
    open(SEEN_FILE, 'a+').close()
    open(SERVERS_FILE, 'a+').close()
    open(SCAN_FILE, 'a+').close()
    

def scan_ip(target):
    ms = minestat.MineStat(address=target[0], port=int(target[1]), timeout=TIMEOUT, query_protocol=minestat.SlpProtocols.JSON)
    
    res = ""
    if ms.online:
        res += (f"{target[0]}\t")
        res += ('%s\t%s/%s\t' % (ms.version, ms.current_players, ms.max_players))
        res += ('%s\t' % ms.slp_protocol)
        #res.append('\tMOTD: %s\n' % ms.motd)
        res += ('%sms\n' % ms.latency)
        if ms.current_players != 0:
            print(res)
        return res
    else:
        return None

def run():
    print("Starting")
    create_files()
    # init threadpool
    pool = ThreadPool(THREADS)
    
    # create seen and servers
    seen = set()
    with open(SEEN_FILE, 'a+') as f: 
        pass    # Create file in case it is not created
    with open(SERVERS_FILE, 'a+'):
        pass
    with open(SEEN_FILE, 'r') as file:
        for line in file:
            seen.add(line.strip())
    
    # set up out
    outf = open(SEEN_FILE, mode='a+')
    
    cnt = 0
    found = 0
    targets = []
    
    def run_batch(args, out_file):
        found = 0
        # run batch of THREADS
        res = pool.map(scan_ip, args)
        # print(f'Completed batch {(cnt // THREADS)}')
        with open(SERVERS_FILE, 'a+') as servers:
            for res_out in res:
                if res_out:
                    found += 1
                    servers.write(res_out)
            
            servers.flush()
        
        # flush seen ips to the seen file
        for ip, port in args:
            out_file.write(ip + '\n')
            
        out_file.flush()
        
        return found
                
    with open(SCAN_FILE, 'r') as file:
        for line in file:
            if cnt % THREADS == 0 and cnt != 0:
                res = run_batch(targets, outf)
                found += res
                targets = []
                
            if line.startswith('#'):
                continue
            
            spl = line.split(' ')
            port = spl[2]
            ip = spl[3]
            
            if ip.strip() in seen:
                continue
            
            targets.append((ip, port))
            cnt += 1
    
    # leftover batch
    res = run_batch(targets, outf)
    found += res

    def cleanup():
        outf.close()

    atexit.register(cleanup)
    print(f"Found {found} servers")
    print("Done!")

run()