from time import sleep
import minestat
from multiprocessing.dummy import Pool as ThreadPool
import atexit

# global vars
THREADS = 1000
SEEN_FILE = 'seen.txt'
SERVERS_FILE = 'servers.txt'
SCAN_FILE = 'scan.txt'
TIMEOUT = 2

def scan_ip(target):
    #print(f"Scanning {target[0]}")
    ms = minestat.MineStat(address=target[0], port=int(target[1]), timeout=TIMEOUT, query_protocol=minestat.SlpProtocols.JSON)
    
    res = []
    if ms.online:
        res.append(f"\nOnline: {target[0]}\n")
        res.append('\tServer is online running version %s with %s out of %s players.\n' % (ms.version, ms.current_players, ms.max_players))
        
    # Bedrock-specific attribute:
        if ms.gamemode:
            res.append('\t[Bedrock] Game mode: %s\n' % ms.gamemode)
            
        #res.append('\tMOTD: %s\n' % ms.motd)
        res.append('\tLatency: %sms\n' % ms.latency)
        res.append('\tConnected using protocol: %s\n' % ms.slp_protocol)
        
        res_out = "".join(res)
        
        #print(res_out)
        return res_out
    else:
        return None

def run():
    print("Starting")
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