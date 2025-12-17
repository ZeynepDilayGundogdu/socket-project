import socket

HOST = "127.0.0.1"
PORT = 5000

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

# ---------- HAMMING ----------
def hamming_encode(data: str) -> str:
    bits = ''.join(format(ord(c), '08b') for c in data)
    encoded = ""

    for i in range(0, len(bits), 4):
        d = bits[i:i+4].ljust(4, '0')
        d1, d2, d3, d4 = map(int, d)

        p1 = d1 ^ d2 ^ d4
        p2 = d1 ^ d3 ^ d4
        p3 = d2 ^ d3 ^ d4

        encoded += f"{p1}{p2}{d1}{p3}{d2}{d3}{d4}"

    return encoded

# ---------- MAIN LOOP ----------
data = input("Gönderilecek metni gir: ")

while True:
    print("\nYöntem seç:")
    print("1 - PARITY")
    print("2 - 2DPARITY")
    print("3 - CRC16")
    print("4 - HAMMING")
    print("5 - Yeni metin gir")
    print("0 - Çıkış")

    choice = input("Seçim: ")

    if choice == "0":
        print("Çıkılıyor...")
        break

    if choice == "5":
        data = input("Yeni metni gir: ")
        continue

    if choice == "1":
        method = "PARITY"
        control = parity_bit(data)
    elif choice == "2":
        method = "2DPARITY"
        control = parity_2d(data)
    elif choice == "3":
        method = "CRC16"
        control = crc16(data)
    elif choice == "4":
        method = "HAMMING"
        control = hamming_encode(data)
    else:
        print("Geçersiz seçim!")
        continue

    packet = f"{data}|{method}|{control}"

    # HER GÖNDERİMDEN ÖNCE SERVER AÇIK OLMALI
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((HOST, PORT))
        client_socket.send(packet.encode())
        client_socket.close()
        print("Gönderildi:", packet)
    except:
        print("Server çalışmıyor! Server.py'yi yeniden başlat.")
