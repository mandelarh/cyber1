import socket

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 1234))
    server_socket.listen(1)
    print("server listening on port 1234...")

    conn, addr = server_socket.accept()

    print(f"connection established with: {addr}")
    conn.send(b"welcome to the server")
    conn.close()

start_server()