import uuid

def generate_unique_email():
    return f"testuser+{uuid.uuid4().hex[:8]}@example.com"