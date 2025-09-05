import string


hex_encoded = "377d1d0a4652543c1f42264d2430421701331a55225b2242570f792919631141294143114d1f034b"
decoded_bytes = bytes.fromhex(hex_encoded)
known_portion = "THM{"
known_key_portion = ""

for i in range(4):
    c = decoded_bytes[i] ^ ord(known_portion[i])
    known_key_portion += chr(c)

print(known_key_portion)
 

possible_chars = string.ascii_letters + string.digits 
possible_keys = []
for char in possible_chars:
    xored = ""
    key_attempt = known_key_portion + char

    for i in range(0,len(decoded_bytes)):
        xored += chr(decoded_bytes[i] ^ ord(key_attempt[i%len(key_attempt)]))

    print(xored, key_attempt)
    