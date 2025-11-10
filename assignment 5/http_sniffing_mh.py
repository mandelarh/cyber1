import pyshark

def follow_tcp_stream(interface, src_ip, dst_ip):

    capture = pyshark.LiveCapture(interface=interface,display_filter=f"ip.src == {src_ip} and ip.dst == {dst_ip} and tcp")

    print("capturing http requests between specified ip addresses:")
    for packet in capture.sniff_continuously(packet_count=5):
        if 'HTTP' in packet:
            print(f"HTTP Packet: {packet.http.request_method} {packet.http.host} {packet.http.request_uri}")

src_ip = input("Enter the source ip address: ")
dst_ip = input("Enter the destination ip address: ")
interface = input("Enter the interface name: ")
follow_tcp_stream(interface, src_ip, dst_ip)