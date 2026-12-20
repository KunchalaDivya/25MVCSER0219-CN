import socket

client_socket = socket.socket(
    socket.AF_INET, socket.SOCK_STREAM
)

client_socket.connect(("127.0.0.1", 5219))

with open("sample.txt", "rb") as file:
    client_socket.sendall(file.read())

print("File sent successfully!")

client_socket.close()