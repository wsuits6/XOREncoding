# XOR encoding is Used in Obfuscation of payloads. 
#  Used to encode shellcode and evade signature detection.'

# XOR encoding function
def xor(data, key):
  if isinstance(data, str): data = data.encode()
  if isinstance(key, str): key = key.encode()
  return bytes([b ^ key[i % len(key)] for i, b in enumerate(data)])
# XOR is its own inverse — same function encodes and decodes

#Payload and Key value
payload = b"\x48\x31\xc0\x50\x48\x89\xe7"
key = b"\xAA"

#ENcoded and decoded key reverse function
encoded = xor(payload, key)
decoded = xor(encoded, key)

# output 
print(f"Original: {payload.hex()}")