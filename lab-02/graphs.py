import matplotlib.pyplot as plt

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

text = input("Enter your text: ")

# Prepare the text
text = text.upper()
text = "".join(char for char in text if char in ALPHABET)

if len(text) < 4:
    print("The text must contain at least 4 letters.")
    exit()

# ==========================================
# MONOGRAM FREQUENCIES
# ==========================================

monofrequencies = [0] * 26

for char in text:
    x = ALPHABET.index(char)
    monofrequencies[x] += 1

for i in range(26):
    monofrequencies[i] = monofrequencies[i] / len(text)

# ==========================================
# TETRAGRAM FREQUENCIES
# ==========================================

tetrafrequencies = [0] * 26 * 26 * 26 * 26

for i in range(len(text) - 3):
    x = (
        ALPHABET.index(text[i]) * 26 * 26 * 26 +
        ALPHABET.index(text[i+1]) * 26 * 26 +
        ALPHABET.index(text[i+2]) * 26 +
        ALPHABET.index(text[i+3])
    )

    tetrafrequencies[x] += 1

for i in range(26 * 26 * 26 * 26):
    tetrafrequencies[i] = tetrafrequencies[i] / (len(text) - 3)

# ==========================================
# MONOGRAM DIAGRAM
# ==========================================

plt.figure(figsize=(12, 5))

plt.bar(
    list(ALPHABET),
    [f * 100 for f in monofrequencies],
    color="steelblue"
)

plt.xlabel("Letters")
plt.ylabel("Frequency (%)")
plt.title("Monogram Frequencies")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# ==========================================
# TOP 10 TETRAGRAMS
# ==========================================

top = sorted(
    range(len(tetrafrequencies)),
    key=lambda i: tetrafrequencies[i],
    reverse=True
)[:10]

labels = []
values = []

for i in top:
    if tetrafrequencies[i] == 0:
        continue

    tetragram = (
        ALPHABET[i // 26**3] +
        ALPHABET[(i // 26**2) % 26] +
        ALPHABET[(i // 26) % 26] +
        ALPHABET[i % 26]
    )

    labels.append(tetragram)
    values.append(tetrafrequencies[i] * 100)

# ==========================================
# TETRAGRAM DIAGRAM
# ==========================================

plt.figure(figsize=(12, 5))

plt.bar(labels, values, color="seagreen")

plt.xlabel("Tetragrams")
plt.ylabel("Frequency (%)")
plt.title("Top 10 Tetragram Frequencies")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# Display both diagrams
plt.show()



# Encryption:
# C_i=(P_i   + K_i) mod 26

# Decryption:
# P_i=(C_i - K_i) mod 26

# Finding the key:
# K_i=(C_i - P_i) mod 26