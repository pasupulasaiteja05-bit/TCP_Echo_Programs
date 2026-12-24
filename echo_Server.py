import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('localhost', 12345))
server.listen(1)

print("Server is waiting for connection...")

conn, addr = server.accept()
print("Client connected!")

while True:
    data = conn.recv(1024)

    if not data:
        break

    print("Client:", data.decode())
    conn.send(data)

conn.close()
server.close()