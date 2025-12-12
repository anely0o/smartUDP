import socket
from packet import LNP

HOST = "127.0.0.1"
PORT = 10000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))

print(f"[LNP SERVER] Running on {HOST}:{PORT}")

# Хранилище сообщений от всех клиентов
messages = {}

while True:
    data, addr = sock.recvfrom(1024)
    ptype, flags, payload = LNP.parse_packet(data)

    client_id = f"{addr[0]}:{addr[1]}"

    if client_id not in messages:
        messages[client_id] = []

    if ptype == LNP.TYPE_PING:
        print(f"[PING] from {client_id}")
        reply = LNP.create_packet(LNP.TYPE_ACK, b"PING_OK")
        sock.sendto(reply, addr)

    elif ptype == LNP.TYPE_NOTIFY:
        text = payload.decode()
        messages[client_id].append(text)

        print(f"[MSG] {client_id}: {text}")
        print(f"    total messages from this client: {len(messages[client_id])}")

        # Автоответ сервера
        server_reply_text = f"Server got: {text}"
        reply = LNP.create_packet(LNP.TYPE_ACK, server_reply_text.encode())
        sock.sendto(reply, addr)

    else:
        print("[UNKNOWN PACKET]")
