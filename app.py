print("🕵️ SECRET AGENT DECODER 🕵️")

message = input("Enter your secret message: ")

encoded = ""

for char in message:
    encoded += chr(ord(char) + 3)

print("\n🔐 Secret Message:")
print(encoded)

decoded = ""

for char in encoded:
    decoded += chr(ord(char) - 3)

print("\n🔓 Decoded Message:")
print(decoded)
