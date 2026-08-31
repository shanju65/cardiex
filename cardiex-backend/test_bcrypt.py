import auth

print("Testing password hashing...")
try:
    hash_str = auth.get_password_hash("password123")
    print("Hash success:", hash_str)
    print("Testing verify...")
    match = auth.verify_password("password123", hash_str)
    print("Verify success:", match)
except Exception as e:
    import traceback
    traceback.print_exc()
