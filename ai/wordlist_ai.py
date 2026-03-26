import itertools

COMMON_PATTERNS = [
    "{}123",
    "{}@123",
    "{}2024",
    "{}_123",
    "{}!",
    "{}@",
]

def generate_wordlist(base_words):
    generated = set()

    # Single words
    for word in base_words:
        generated.add(word)

        for pattern in COMMON_PATTERNS:
            generated.add(pattern.format(word))

        generated.add(word.capitalize())
        generated.add(word.upper())

    # 🔥 NEW: Combine words into phrases
    for combo in itertools.permutations(base_words, 2):
        phrase = " ".join(combo)
        generated.add(phrase)

    return list(generated)