# test_encryption.py
from dil_gcm_envelope import encrypt, decrypt
import json

password = "test-password-123"
test_data = {"message": "Hello from Python", "number": 42}

print('Original:', test_data)

# Encrypt
encrypted = encrypt(password, test_data)
print('\nEncrypted envelope:')
print('payload:', encrypted['payload'])
print('iv:', encrypted['iv'])
print('tag:', encrypted['tag'])

# Decrypt
decrypted_bytes = decrypt(password, encrypted['payload'], encrypted['iv'], encrypted['tag'])
decrypted_data = json.loads(decrypted_bytes.decode())
print('\nDecrypted:', decrypted_data)
print('Match:', test_data == decrypted_data)