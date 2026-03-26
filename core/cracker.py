from concurrent.futures import ThreadPoolExecutor
from tqdm import tqdm
from core.hash_engine import hash_word

def crack_hash(target_hash, wordlist, hash_type, threads=4):
    found = None

    def worker(word):
        nonlocal found
        if found:
            return
        if hash_word(word, hash_type) == target_hash:
            found = word

    with ThreadPoolExecutor(max_workers=threads) as executor:
        list(tqdm(executor.map(worker, wordlist), total=len(wordlist)))

    return found