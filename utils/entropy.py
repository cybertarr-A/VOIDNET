import math

def calculate_entropy(password):
    pool = 0
    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(not c.isalnum() for c in password):
        pool += 32

    if pool == 0:
        return 0

    return len(password) * math.log2(pool)

def classify_entropy(entropy):
    if entropy < 28:
        return "WEAK"
    elif entropy < 50:
        return "MEDIUM"
    elif entropy < 80:
        return "STRONG"
    return "VERY STRONG"
