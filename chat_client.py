
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('localhost', 12346))

print("Connected to Chat Server")

while True:
    msg = input("Client: ")
    client.send(msg.encode())

    if msg.lower() == 'exit':
        break

    reply = client.recv(1024).decode()
    print("Server:", reply)

    if reply.lower() == 'exit':
        break

client.close()