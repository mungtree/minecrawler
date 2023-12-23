import uuid

def generate_key():
    id = str(uuid.uuid4())
    return id

generate_key()