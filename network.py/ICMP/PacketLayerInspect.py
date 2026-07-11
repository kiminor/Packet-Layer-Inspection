from scapy.all import IP, ICMP, sr1, TCP


def ICMP_send(ds1):
    pkt=IP(dst=ds1)/ICMP()
    result=sr1(pkt,timeout=2,verbose=0)
    if result:
        result.show()
    else:
        print("No response received (timeout or unreachable).")   

def TCP_send(ds1,port):
    pkt=IP(dst=ds1)/TCP(dport=port,flags="S")
    result=sr1(pkt,timeout=2,verbose=0)
    if result:
        result.show()
    else:
        print("No response received (timeout or unreachable).") 
d_ip="8.8.8.8"
ICMP_send(d_ip)
TCP_send(d_ip, 53)                    


