import pyshark

def start_sniffing(interface):

    print("starting packet sniffing")
    capture = pyshark.LiveCapture(interface=interface)

    for packet in capture.sniff_continuously(packet_count=10):

        if 'DNS' in packet:
            src_ip = packet.ip.src
            dst_ip = packet.ip.dst
            query = packet.dns.qry_name
            print(f"DNS Query: {src_ip} -> {dst_ip} : {query}")

        elif 'TCP' in packet:
            print(f"TCP Packet: {packet.ip.src} -> {packet.ip.dst} on port {packet.tcp.dstport}")

interface = input("Enter the interface name: ")
start_sniffing(interface)