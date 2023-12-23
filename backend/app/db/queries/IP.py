from app.internal.helpers.guard import guard
from ..schemas.IP import IP

message = "IP not in database"

def get_server_by_ip_and_port(ip: str, port: int) -> IP:
    return guard(IP.query.filter(IP.IP == ip and IP.Port == port).first(), message)

def get_top_servers(n: int):
    res = IP.query.filter().limit(n).all()
    
    res = list(map(lambda ip: ip.as_json, res))
    return guard(res, "Failed to Query IPs")
    