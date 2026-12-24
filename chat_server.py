
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('localhost', 12346))
server.listen(1)

print("Chat Server waiting...")

conn, addr = server.accept()
print("Client connected!")

while True:
    msg = conn.recv(1024).decode()

    if msg.lower() == 'exit':
        print("Client disconnected")
        break

    print("Client:", msg)

    reply = input("Server: ")
    conn.send(reply.encode())

    if reply.lower() == 'exit':
        break

conn.close()
server.close()