import socket
def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 1234))

    message = client_socket.recv(1024)
    print("server message:", message.decode())
    client_socket.close()

start_client()