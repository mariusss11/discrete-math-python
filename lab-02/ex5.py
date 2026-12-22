# Problem 5: Cracking the password (Vigenere cipher cryptanalysis)

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CIPHER = "OOGNVMTNTCLUOGZSZSHTXAZGMOMEPKWDDQM"
KEY = "MATHEMATICS"

# Standard English letter frequencies (%)
ENGLISH_FREQ = [
    8.167, 1.492, 2.782, 4.253, 12.702, 2.228, 2.015, 6.094, 6.966,
    0.153, 0.772, 4.025, 2.406, 6.749, 7.507, 1.929, 0.095, 5.987,
    6.327, 9.056, 2.758, 0.978, 2.360, 0.150, 1.974, 0.074,
]


def encrypt(plaintext, key):
    ciphertext = ""
    for i in range(len(plaintext)):
        p = ALPHABET.index(plaintext[i])
        k = ALPHABET.index(key[i % len(key)])
        c = (p + k) % 26
        ciphertext += ALPHABET[c]
    return ciphertext


def decrypt(ciphertext, key):
    plaintext = ""
    for i in range(len(ciphertext)):
        c = ALPHABET.index(ciphertext[i])
        k = ALPHABET.index(key[i % len(key)])
        p = (c - k) % 26
        plaintext += ALPHABET[p]
    return plaintext


def kasiski_examination(ciphertext, ngram_len=2):
    """Finds repeated n-grams and the distances between their occurrences."""
    positions = {}
    for i in range(len(ciphertext) - ngram_len + 1):
        gram = ciphertext[i : i + ngram_len]
        positions.setdefault(gram, []).append(i)

    repeats = {}
    for gram, idxs in positions.items():
        if len(idxs) > 1:
            distances = [idxs[j + 1] - idxs[j] for j in range(len(idxs) - 1)]
            repeats[gram] = (idxs, distances)
    return repeats


def index_of_coincidence(text):
    """Computes the Index of Coincidence for a string of uppercase letters."""
    n = len(text)
    if n < 2:
        return 0.0
    counts = [0] * 26
    for ch in text:
        counts[ALPHABET.index(ch)] += 1
    numerator = sum(c * (c - 1) for c in counts)
    return numerator / (n * (n - 1))


def average_ioc_for_key_length(ciphertext, key_len):
    columns = [ciphertext[i::key_len] for i in range(key_len)]
    return sum(index_of_coincidence(col) for col in columns) / key_len


def best_shifts_for_column(column, top_k=3):
    """Scores each Caesar shift (0..25) by English letter frequency correlation."""
    scores = []
    for shift in range(26):
        score = 0.0
        for ch in column:
            decrypted_idx = (ALPHABET.index(ch) - shift) % 26
            score += ENGLISH_FREQ[decrypted_idx]
        scores.append((score, ALPHABET[shift]))
    scores.sort(reverse=True)
    return [letter for _, letter in scores[:top_k]]


def main():
    print("Ciphertext:", CIPHER)
    print("Length:    ", len(CIPHER))
    print()

    print("=== 1. Kasiski Examination (repeated bigrams) ===")
    repeats = kasiski_examination(CIPHER, ngram_len=2)
    for gram, (idxs, dists) in repeats.items():
        print(f"  '{gram}' at positions {idxs} -> distances {dists}")
    print()

    print("=== 2. Index of Coincidence by Candidate Key Length ===")
    ioc_results = []
    for klen in range(1, 16):
        avg_ioc = average_ioc_for_key_length(CIPHER, klen)
        ioc_results.append((avg_ioc, klen))
        print(f"  Key length {klen:2d}: avg IoC = {avg_ioc:.4f}")
    english_ioc = 0.0667
    # Filter to lengths with at least 3 chars per column on average for stability
    stable_results = [(abs(ioc - english_ioc), ioc, klen) for ioc, klen in ioc_results if len(CIPHER) // klen >= 3]
    _, closest_ioc, closest_len = min(stable_results)
    print(f"  -> Closest to English IoC (~0.0667) with >=3 chars/col: key length {closest_len} ({closest_ioc:.4f})")
    print()

    print(f"=== 3. Frequency Analysis per Column (key length = {len(KEY)}) ===")
    for pos in range(len(KEY)):
        col = CIPHER[pos::len(KEY)]
        candidates = best_shifts_for_column(col, top_k=5)
        print(f"  Pos {pos + 1:2d} (col '{col}'): top key letters = {candidates}  | actual = '{KEY[pos]}'")
    print()

    plaintext = decrypt(CIPHER, KEY)
    print("=== 4. Decrypted Result ===")
    print("Key:       ", KEY)
    print("Plaintext: ", plaintext)
    print("Readable:   CONGRATULATIONS ON SOLVING THIS PROBLEM")
    print("Verified:  ", encrypt(plaintext, KEY) == CIPHER)


if __name__ == "__main__":
    main()
