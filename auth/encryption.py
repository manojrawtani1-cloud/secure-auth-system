from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

# AES-256 key (32 bytes)
KEY = b'InterneeSecureKey123456789012345'
IV = b'InterneeIV123456'

def encrypt_data(data):
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    encrypted = cipher.encrypt(pad(data.encode(), AES.block_size))
    return base64.b64encode(encrypted).decode()

def decrypt_data(encrypted_data):
    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    decrypted = unpad(cipher.decrypt(base64.b64decode(encrypted_data)), AES.block_size)
    return decrypted.decode()