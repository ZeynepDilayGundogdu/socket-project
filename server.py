import socket
import random

HOST = "127.0.0.1"
PORT_CLIENT1 = 5000
PORT_CLIENT2 = 6000

def corrupt(data: str) -> str:
    if len(data) == 0:
        return data

    choice = random.choice(["flip", "replace", "delete"])

    if choice == "flip":
        i = random.randint(0, len(data)-1)
        c = chr(ord(data[i]) ^ 1)
        return data[:i] + c + data[i+1:]

    if choice == "replace":
        i = random.randint(0, len(data)-1)
        return data[:i] + random.choice("ABCXYZ") + data[i+1:]

    if choice == "delete" and len(data) > 1:
        i = random.randint(0, len(data)-1)
        return data[:i] + data[i+1:]

    return data

# ---------- RECEIVE ----------
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT_CLIENT1))
server_socket.listen(1)

print("Server: Client1 bekleniyor...")

conn1, _ = server_socket.accept()
packet = conn1.recv(4096).decode()
conn1.close()
server_socket.close()

print("Server aldı:", packet)

data, method, control = packet.split("|", 2)

corrupted_data = corrupt(data)
new_packet = f"{corrupted_data}|{method}|{control}"

print("Server bozdu:", new_packet)

# ---------- SEND ----------
client2_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client2_socket.connect((HOST, PORT_CLIENT2))
client2_socket.send(new_packet.encode())
client2_socket.close()

print("Server Client2'ye gönderdi.")
