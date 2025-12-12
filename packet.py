# packet.py
class LNP:
    TYPE_PING = 0
    TYPE_NOTIFY = 1
    TYPE_ACK = 2

    @staticmethod
    def create_packet(packet_type, payload=b"", flags=0):
        length = len(payload)
        if length > 255:
            raise ValueError("Payload too long (max 255 bytes)")

        return bytes([packet_type, flags, length]) + payload

    @staticmethod
    def parse_packet(packet):
        if len(packet) < 3:
            raise ValueError("Invalid packet")

        packet_type = packet[0]
        flags = packet[1]
        length = packet[2]
        payload = packet[3:3+length]

        return packet_type, flags, payload
