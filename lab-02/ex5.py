
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
CIPHER = "OOGNVMTNTCLUOGZSZSHTXAZGMOMEPKWDDQM"
KEY = "MATHEMATICS"

def encrypt(plaintext,key):
    ciphertext = ''
    for i in range(len(plaintext)):
        p = ALPHABET.index(plaintext[i])
        k = ALPHABET.index(key[i%len(key)])
        c = (p + k) % 26
        ciphertext += ALPHABET[c]
    return ciphertext

def decrypt(ciphertext,key):
    plaintext = ''
    for i in range(len(ciphertext)):
        p = ALPHABET.index(ciphertext[i])
        k = ALPHABET.index(key[i%len(key)])
        c = (p - k) % 26
        plaintext += ALPHABET[c]
    return plaintext

print(decrypt(CIPHER,KEY))