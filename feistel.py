
# CNS Lab: Feistel Cipher
# User A encrypts and User B decrypts

KEYS = [1, 2, 3, 4]


def f_function(right, key):
    return (right + key) & 0x0F


def encrypt_byte(value):
    left = value >> 4
    right = value & 0x0F

    for key in KEYS:
        left, right = right, left ^ f_function(right, key)

    return (left << 4) | right


def decrypt_byte(value):
    left = value >> 4
    right = value & 0x0F

    for key in reversed(KEYS):
        left, right = right ^ f_function(left, key), left

    return (left << 4) | right


def encrypt(message):
    return " ".join(
        f"{encrypt_byte(b):02X}"
        for b in message.encode("utf-8")
    )


def decrypt(ciphertext):
    data = bytes(
        decrypt_byte(int(x, 16))
        for x in ciphertext.split()
    )
    return data.decode("utf-8")


print("=== FEISTEL CIPHER ===")
print("1. User A: Encrypt message")
print("2. User B: Decrypt message")

choice = input("Choose option (1/2): ")

if choice == "1":
    message = input("User A, enter message: ")
    ciphertext = encrypt(message)
    print("Encrypted ciphertext:", ciphertext)

elif choice == "2":
    ciphertext = input("User B, enter ciphertext: ")
    try:
        print("Decrypted message:", decrypt(ciphertext))
    except (ValueError, UnicodeDecodeError):
        print("Invalid ciphertext!")

else:
    print("Invalid choice!")
