import math

def calculate_entropy(file_path):
    with open(file_path, 'rb') as f:
        data = f.read()

    if len(data) == 0:
        return 0

    byte_freq = {}
    for byte in data:
        byte_freq[byte] = byte_freq.get(byte, 0) + 1

    entropy = 0
    for freq in byte_freq.values():
        p = freq / len(data)
        entropy -= p * math.log2(p)

    return entropy
