import socket

HOST = "127.0.0.1"
PORT = 6000

# ---------- PARITY ----------
def parity_bit(data: str) -> str:
    bits = ''.join(format(ord(c), '08b') for c in data)
    return str(bits.count('1') % 2)

# ---------- 2D PARITY ----------
def parity_2d(data: str) -> str:
    rows = [format(ord(c), '08b') for c in data]
    row_parity = ''.join(str(r.count('1') % 2) for r in rows)

    col_parity = ''
    for i in range(8):
        col_bits = [row[i] for row in rows]
        col_parity += str(col_bits.count('1') % 2)

    return row_parity + "|" + col_parity

# ---------- CRC16 ----------
def crc16(data: str) -> str:
    crc = 0xFFFF
    for c in data.encode():
        crc ^= c << 8
        for _ in range(8):
            if crc & 0x8000:
                crc = (crc << 1) ^ 0x1021
            else:
                crc <<= 1
            crc &= 0xFFFF
    return format(crc, "04X")

# ---------- RECEIVE ----------
client2_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client2_socket.bind((HOST, PORT))
client2_socket.listen(1)

print("Client2 veri bekliyor...")

conn, _ = client2_socket.accept()
packet = conn.recv(4096).decode()
conn.close()
client2_socket.close()

data, method, incoming_control = packet.split("|", 2)

if method == "PARITY":
    computed = parity_bit(data)
elif method == "2DPARITY":
    computed = parity_2d(data)
elif method == "CRC16":
    computed = crc16(data)
elif method == "HAMMING":
    computed = "N/A (Hamming düzeltme amaçlı)"
else:
    computed = "UNKNOWN"

print("\nReceived Data :", data)
print("Method :", method)
print("Sent Check Bits :", incoming_control)
print("Computed Check Bits :", computed)

if incoming_control == computed:
    print("Status : DATA CORRECT")
else:
    print("Status : DATA CORRUPTED")
