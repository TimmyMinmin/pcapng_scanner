from scapy.all import rdpcap

packets = rdpcap("challenge.pcapng")

for i, pkt in enumerate(packets):
    raw = bytes(pkt)
    print(f"--- Packet {i} ---")
    print(raw)
