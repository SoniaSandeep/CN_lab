def crc(data, poly):
    degree = len(poly) - 1
    data = data + "0" * degree

    data = list(data)

    for i in range(len(data) - degree):
        if data[i] == "1":
            for j in range(len(poly)):
                if data[i + j] == poly[j]:
                    data[i + j] = "0"
                else:
                    data[i + j] = "1"

    return "".join(data[-degree:])


data = input("Enter the data: ")
poly = input("Enter the polynomial: ")

remainder = crc(data, poly)
transmitted = data + remainder

print("CRC remainder:", remainder)
print("Transmitted data:", transmitted)

check = crc(transmitted, poly)

if "1" not in check:
    print("CRC check: No error detected")
else:
    print("CRC check: Error detected")
