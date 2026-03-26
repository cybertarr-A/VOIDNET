import hashlib

def detect_hash_type(hash_str):
    length = len(hash_str)
    if length == 32:
        return "md5"
    elif length == 40:
        return "sha1"
    elif length == 64:
        return "sha256"
    return None

def hash_word(word, hash_type):
    if hash_type == "md5":
        return hashlib.md5(word.encode()).hexdigest()
    elif hash_type == "sha1":
        return hashlib.sha1(word.encode()).hexdigest()
    elif hash_type == "sha256":
        return hashlib.sha256(word.encode()).hexdigest()
    return None