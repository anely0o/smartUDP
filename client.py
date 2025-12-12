import socket
from packet import LNP

SERVER = ("127.0.0.1", 10000)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(1.0)

def send_notify(message):
    payload = message.encode()
    packet = LNP.create_packet(LNP.TYPE_NOTIFY, payload)

    for attempt in range(3):
        sock.sendto(packet, SERVER)
        print(f"[CLIENT] Sent NOTIFY (attempt {attempt+1})")

        try:
            data, _ = sock.recvfrom(1024)
            ptype, flags, payload = LNP.parse_packet(data)
            if ptype == LNP.TYPE_ACK:
                print("[CLIENT] ACK received:", payload.decode())
                return True
        except socket.timeout:
            print("[CLIENT] Timeout, retrying...")
        except ConnectionResetError:
            print("[CLIENT] Server not available or reset the connection, retrying...")

    print("[CLIENT] Failed to deliver message.")
    return False


if __name__ == "__main__":
    print("LNP Client started. Type messages, or 'exit' to quit.")

    while True:
        msg = input("> ")

        if msg.lower() == "exit":
            break

        send_notify(msg)
