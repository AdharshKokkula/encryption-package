from dil_gcm_envelope import encrypt, decrypt
import json

# Example 1: Basic Example
def basic_sha256_example():    
    password = "my-secret-key"
    data = {"message": "Hello World", "number": 123}
    
    print(f"Password: {password}")
    print(f"Original Data: {data}")
    
    # Encrypt
    encrypted = encrypt(password, data)
    print(f"\nEncrypted Envelope:")
    print(f"  payload: {encrypted['payload']}...")
    print(f"  iv: {encrypted['iv']}")
    print(f"  tag: {encrypted['tag']}")
    
    # Decrypt
    plaintext_bytes = decrypt(
        password,
        encrypted["payload"],
        encrypted["iv"],
        encrypted["tag"]
    )
    decrypted_data = json.loads(plaintext_bytes.decode())
    print(f"\nDecrypted Data: {decrypted_data}")
    print(f"Match: {data == decrypted_data}")
    print()

# Example 2: Encrypt String Data
def string_encryption_example():
    print("string encryption")
    password = "secure-password-123"
    message = "This is a secret message!"
    
    print(f"Original Message: {message}")
    
    # Encrypt string
    encrypted = encrypt(password, message)
    print(f"\nEncrypted:")
    print(f"  payload: {encrypted['payload'][:60]}...")
    print(f"  iv: {encrypted['iv']}")
    print(f"  tag: {encrypted['tag']}")
    
    # Decrypt
    plaintext_bytes = decrypt(
        password,
        encrypted["payload"],
        encrypted["iv"],
        encrypted["tag"]
    )
    decrypted_message = plaintext_bytes.decode()
    print(f"\nDecrypted Message: {decrypted_message}")
    print()


# Example 3: Encrypt Binary Data
def binary_encryption_example():
    print("binary encryption")
    password = "binary-data-password"
    binary_data = b"\x01\x02\x03ABC123\xff\xfe"
    
    print(f"Original Binary: {binary_data}")
    print(f"Binary Length: {len(binary_data)} bytes")
    
    # Encrypt
    encrypted = encrypt(password, binary_data)
    print(f"\nEncrypted:")
    print(f"  payload: {encrypted['payload'][:60]}...")
    print(f"  iv: {encrypted['iv']}")
    print(f"  tag: {encrypted['tag']}")
    
    # Decrypt
    plaintext_bytes = decrypt(
        password,
        encrypted["payload"],
        encrypted["iv"],
        encrypted["tag"]
    )
    print(f"\nDecrypted Binary: {plaintext_bytes}")
    print(f"Match: {binary_data == plaintext_bytes}")
    print()


# Example 4: Strong Mode with PBKDF2 
def pbkdf2_strong_mode_example():
    print("pbkdf2 strong mode")
    password = "my-strong-password"
    sensitive_text = "Top Secret Information - Credit Card: 4532-1234-5678-9010"
    
    print(f"Original Text: {sensitive_text}")
    
    # Encrypt with PBKDF2
    encrypted = encrypt(
        password,
        sensitive_text,
        use_pbkdf2=True,
        pbkdf2_iterations=200_000
    )
    
    print(f"\nEncrypted with PBKDF2:")
    print(f"  payload: {encrypted['payload'][:60]}...")
    print(f"  iv: {encrypted['iv']}")
    print(f"  tag: {encrypted['tag']}")
    print(f"  salt: {encrypted['salt']}")
    print(f"  iterations: 200,000")
    
    # Decrypt with PBKDF2
    plaintext_bytes = decrypt(
        password,
        encrypted["payload"],
        encrypted["iv"],
        encrypted["tag"],
        salt_b64=encrypted["salt"],
        pbkdf2_iterations=200_000
    )
    decrypted_text = plaintext_bytes.decode()
    print(f"\nDecrypted Text: {decrypted_text}")
    print(f"Match: {sensitive_text == decrypted_text}")
    print()


# Example 5: Complex JSON Object Encryption
def complex_json_example():
    print("Complex JSON Object Encryption")
    
    password = "json-encryption-key"
    
    user_data = {
        "user_id": 12345,
        "username": "john_doe",
        "email": "john@example.com",
        "profile": {
            "first_name": "John",
            "last_name": "Doe",
            "age": 30,
            "address": {
                "street": "123 Main St",
                "city": "New York",
                "country": "USA"
            }
        },
        "sensitive": {
            "ssn": "123-45-6789",
            "credit_cards": ["4532-****-****-9010", "5432-****-****-1098"],
            "account_balance": 50000.00
        },
        "preferences": ["dark_mode", "notifications_on"]
    }
    
    print(f"Original Data:")
    print(json.dumps(user_data, indent=2))
    
    # Encrypt
    encrypted = encrypt(password, user_data)
    print(f"\nEncrypted Envelope:")
    print(f"  payload: {encrypted['payload'][:60]}...")
    print(f"  iv: {encrypted['iv']}")
    print(f"  tag: {encrypted['tag']}")
    
    # Decrypt
    plaintext_bytes = decrypt(
        password,
        encrypted["payload"],
        encrypted["iv"],
        encrypted["tag"]
    )
    decrypted_data = json.loads(plaintext_bytes.decode())
    print(f"\nDecrypted Data:")
    print(json.dumps(decrypted_data, indent=2))
    print()


# Example 6: Error Handling - Wrong Password
def error_handling_example():
    
    correct_password = "correct-password"
    wrong_password = "wrong-password"
    data = "Secret information"
    
    # Encrypt with correct password
    encrypted = encrypt(correct_password, data)
    print(f"Data encrypted successfully")
    
    # Try to decrypt with wrong password
    print("\nTest 1: Wrong password")
    try:
        plaintext = decrypt(
            wrong_password,
            encrypted["payload"],
            encrypted["iv"],
            encrypted["tag"]
        )
        print(f"  Decrypted: {plaintext.decode()}")
    except Exception as error:
        print(f"  ✓ Decryption failed as expected: {type(error).__name__}")
        print(f"    Message: {str(error)[:80]}")
    
    # Try with tampered payload
    print("\nTest 2: Tampered payload")
    try:
        tampered_payload = encrypted["payload"][:-10] + "AAAAAAAAAA"
        plaintext = decrypt(
            correct_password,
            tampered_payload,
            encrypted["iv"],
            encrypted["tag"]
        )
        print(f"  Decrypted: {plaintext.decode()}")
    except Exception as error:
        print(f"  ✓ Decryption failed as expected: {type(error).__name__}")
        print(f"    AES-GCM authenticated encryption rejected tampered data")
    
    # Successful decryption
    print("\nTest 3: Correct password")
    try:
        plaintext = decrypt(
            correct_password,
            encrypted["payload"],
            encrypted["iv"],
            encrypted["tag"]
        )
        print(f"  ✓ Successfully decrypted: {plaintext.decode()}")
    except Exception as error:
        print(f"  Error: {error}")
    print()


# Example 7: Database Field Encryption
class SecureDatabase:    
    def __init__(self, encryption_password, use_pbkdf2=False):
        self.password = encryption_password
        self.use_pbkdf2 = use_pbkdf2
        self.records = []
    
    def add_user(self, name, email, ssn, credit_card):
        """Add user with encrypted sensitive fields"""
        
        # Encrypt SSN
        ssn_encrypted = encrypt(
            self.password, 
            ssn, 
            use_pbkdf2=self.use_pbkdf2,
            pbkdf2_iterations=200_000 if self.use_pbkdf2 else None
        )
        
        # Encrypt credit card
        cc_encrypted = encrypt(
            self.password, 
            credit_card,
            use_pbkdf2=self.use_pbkdf2,
            pbkdf2_iterations=200_000 if self.use_pbkdf2 else None
        )
        
        record = {
            "id": len(self.records) + 1,
            "name": name,
            "email": email,
            "ssn_payload": ssn_encrypted["payload"],
            "ssn_iv": ssn_encrypted["iv"],
            "ssn_tag": ssn_encrypted["tag"],
            "ssn_salt": ssn_encrypted.get("salt"),
            "cc_payload": cc_encrypted["payload"],
            "cc_iv": cc_encrypted["iv"],
            "cc_tag": cc_encrypted["tag"],
            "cc_salt": cc_encrypted.get("salt")
        }
        
        self.records.append(record)
        return record
    
    def get_user_decrypted(self, user_id):
        """Retrieve user with decrypted sensitive fields"""
        for record in self.records:
            if record["id"] == user_id:
                # Decrypt SSN
                ssn_bytes = decrypt(
                    self.password,
                    record["ssn_payload"],
                    record["ssn_iv"],
                    record["ssn_tag"],
                    salt_b64=record["ssn_salt"],
                    pbkdf2_iterations=200_000 if self.use_pbkdf2 else None
                )
                
                # Decrypt credit card
                cc_bytes = decrypt(
                    self.password,
                    record["cc_payload"],
                    record["cc_iv"],
                    record["cc_tag"],
                    salt_b64=record["cc_salt"],
                    pbkdf2_iterations=200_000 if self.use_pbkdf2 else None
                )
                
                return {
                    "id": record["id"],
                    "name": record["name"],
                    "email": record["email"],
                    "ssn": ssn_bytes.decode(),
                    "credit_card": cc_bytes.decode()
                }
        return None


def database_example():
    print("Database Field Encryption")
    
    db_password = "database-master-key-2024"
    db = SecureDatabase(db_password, use_pbkdf2=True)
    
    # Add users
    print("Adding users to database...")
    db.add_user(
        name="Alice Smith",
        email="alice@example.com",
        ssn="123-45-6789",
        credit_card="4532-1234-5678-9010"
    )
    
    db.add_user(
        name="Bob Johnson",
        email="bob@example.com",
        ssn="987-65-4321",
        credit_card="5432-9876-5432-1098"
    )
    
    print(f"Added {len(db.records)} users")
    
    # Show encrypted storage
    print("\nEncrypted records in database:")
    for record in db.records[:1]:  # Show only first record
        print(f"  User ID: {record['id']}")
        print(f"  Name: {record['name']}")
        print(f"  Email: {record['email']}")
        print(f"  SSN (encrypted):")
        print(f"    payload: {record['ssn_payload'][:50]}...")
        print(f"    iv: {record['ssn_iv']}")
        print(f"    tag: {record['ssn_tag']}")
        print(f"    salt: {record['ssn_salt']}")
    
    # Retrieve and decrypt
    print("\n" + "="*70)
    print("Decrypting User 1:")
    user = db.get_user_decrypted(1)
    print(f"  Name: {user['name']}")
    print(f"  Email: {user['email']}")
    print(f"  SSN: {user['ssn']}")
    print(f"  Credit Card: {user['credit_card']}")
    print()


# Main Execution
if __name__ == "__main__":
    print("DIL GCM Envelope")
    print()
    
    try:
        basic_sha256_example()
        string_encryption_example()
        binary_encryption_example()
        pbkdf2_strong_mode_example()
        complex_json_example()
        error_handling_example()
        database_example()
        
        print("=" * 70)
        print("All examples completed successfully!")
        
    except Exception as e:
        print(f"Error running examples: {e}")