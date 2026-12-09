bucket_size = int(input("Enter bucket capacity: "))
out_rate = int(input("Enter output rate: "))
n = int(input("Enter number of packets: "))

bucket = 0

for i in range(n):
    packet = int(input("Enter packet size: "))

    if bucket + packet <= bucket_size:
        bucket += packet
        print("Packet accepted")
    else:
        print("Packet dropped")

    sent = min(bucket, out_rate)
    bucket -= sent

    print("Sent:", sent)
    print("Packets left in bucket:", bucket)
