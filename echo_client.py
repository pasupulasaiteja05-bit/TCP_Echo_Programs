
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('localhost', 12345))

while True:
    msg = input("Enter message: ")

    if msg.lower() == 'exit':
        break

    client.send(msg.encode())

    data = client.recv(1024)
    print("Echo from Server:", data.decode())

client.close()
