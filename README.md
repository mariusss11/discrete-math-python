# Discrete Mathematics: Seminar / Lab Work

Solutions to the **Discrete Mathematics (MD)** lab assignments at UTM, written in Python.
The labs cover sets and logic, number theory and cryptography, string algorithms and graph theory, and there is some data analysis at the end.

There are three labs (`lab-01` to `lab-03`). Each one has standalone scripts (`ex*.py`) plus any data files they need. The Jupyter notebooks in [`notebooks/`](notebooks/) let you run everything with sample inputs in one click.

---

## Project structure

```text
seminars/
├── lab-01/                     # Python basics: sets, logic, permutations
│   ├── ex1.py                  # Power set → subsets of size 3 and 4
│   ├── ex1-simple.py           # Full power set (recursive)
│   ├── ex2.py                  # XNOR of 2 inputs
│   ├── ex2-3.py                # XNOR of 3 inputs
│   ├── ex3.py                  # Largest smaller number with the same digits
│   ├── ex4.py                  # Truth-table generator for boolean expressions
│   ├── ex5.py                  # Sierpinski carpet (writes carpet.txt)
│   ├── carpet.txt              # Output of ex5.py
│   └── truth_table.png         # Expected truth table for ex4
├── lab-02/                     # Cryptography & strings
│   ├── ex1.py                  # Break RSA moduli that share a prime (gcd attack)
│   ├── ex2.py                  # Toy RSA: key generation, encrypt/decrypt menu
│   ├── ex3.py                  # Password strength: minimum fix cost (DP)
│   ├── ex4.py                  # Shortest palindrome by prepending characters
│   ├── ex5.py                  # Vigenère cryptanalysis (Kasiski + IoC + frequency)
│   ├── graphs.py               # Monogram & tetragram frequency charts (matplotlib)
│   └── bonus/
│       ├── mastermind.py       # Mastermind, terminal version
│       └── mastermind_gui.py   # Mastermind, Tkinter GUI
├── lab-03/                     # Graphs & data analysis
│   ├── ex1.py                  # Minimum semesters for courses (topological layers)
│   ├── ex2.py                  # Cheapest flights within K stops (Bellman-Ford)
│   ├── ex3.py                  # Social network analysis (networkx)
│   ├── ex4.py                  # Twitter hashtags & sentiment (AFINN-111)
│   ├── matrix.txt              # 20×20 friendship adjacency matrix
│   ├── influence.txt           # Posting rate per person
│   ├── interests.txt           # List of known interests
│   ├── people_interests.txt    # Interests of each person
│   ├── tweets.json             # 3,244 tweets
│   ├── AFINN-111.txt           # Word → sentiment score dictionary
│   └── scores.txt              # Output of ex4.py (tweet id + score)
├── notebooks/                  # Jupyter notebooks that run the labs
│   ├── runner.py               # Helper: run scripts with pre-filled input()
│   ├── lab-01.ipynb
│   ├── lab-02.ipynb
│   └── lab-03.ipynb
├── python_crash_course.txt     # Python syntax cheat-sheet (reference only)
├── requirements.txt
└── README.md
```

---

## Requirements

- **Python 3.8+**. `pow(e, -1, phi)` in `lab-02/ex2.py` needs 3.8 or newer.
- Third-party packages: `matplotlib` (for `graphs.py`), `networkx` (for `lab-03/ex3.py`) and `jupyter` (for the notebooks).
- **Tkinter**, only for the Mastermind GUI. It usually ships with Python. On Debian/Ubuntu: `sudo apt install python3-tk`.

Every other script uses only the standard library. Several of them deliberately use no libraries at all, as the assignments require.

### Setup

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

---

## Running the code

### Option A: Jupyter notebooks (recommended)

```bash
jupyter notebook notebooks/      # or: jupyter lab notebooks/
```

Open `lab-01.ipynb`, `lab-02.ipynb` or `lab-03.ipynb` and choose **Run All**. Each exercise has a short explanation and a cell that runs the real script with sample input:

```python
from runner import run, load_module, launch

run("lab-01/ex3.py", ["531"])                      # feed input() answers as a list
run("lab-03/ex1.py", ["3 2", "1 3", "2 3"])         # one item per input() call
run("lab-02/ex4.py")                                # no list → type input interactively
rsa = load_module("lab-02/ex2.py")                  # import functions without running main()
launch("lab-02/bonus/mastermind_gui.py")            # open a GUI in a separate process
```

> [!TIP]
> If Jupyter opens the wrong app (for example Slack) instead of your browser, start it without auto-opening a browser and paste the printed `http://localhost:8888/...?token=...` link into your browser yourself:
>
> ```bash
> jupyter notebook notebooks/ --no-browser
> # or pick the browser explicitly:
> jupyter notebook notebooks/ --ServerApp.use_redirect_file=False --ServerApp.browser="firefox %s"
> ```
>
> You can also open the `.ipynb` files directly in VS Code or PyCharm, which run notebooks natively.

`run()` executes the script inside the kernel with the script's folder as the working directory. Plots appear inline, and output files (`carpet.txt`, `scores.txt`) are written to the same place as when you run the script from a terminal.

### Option B: terminal

Run each script from **inside its lab folder**. `lab-01/ex5.py` writes `carpet.txt` to the current directory.

```bash
cd lab-01
python3 ex3.py
```

Most scripts read from standard input, so you can also pipe input in:

```bash
echo "1 2 3 4" | python3 lab-01/ex1.py
printf "3 2\n1 3\n2 3\n" | python3 lab-03/ex1.py
```

---

## Exercises at a glance

### Lab 01: Python basics

| Script | Task | Input | Example |
|---|---|---|---|
| `ex1.py` | Remove duplicates, build the power set, print subsets of size **3 or 4** | one line of items | `1 2 3 4` → `[[1, 2, 3], [1, 2, 4], [1, 3, 4], [2, 3, 4], [1, 2, 3, 4]]` |
| `ex1-simple.py` | Full power set with recursion (include/exclude) | one line of integers | `1 2 3` → all 8 subsets |
| `ex2.py` | `A XNOR B` (`1`/`true` = True) | 2 lines | `1`, `0` → `XNOR: 0` |
| `ex2-3.py` | `(A XNOR B) XNOR C` | 3 lines | `1`, `0`, `1` → `XNOR: 0` |
| `ex3.py` | Largest number **smaller** than N with the same digits | one integer | `531` → `513`; `1234` → `No smaller number exists` |
| `ex4.py` | Truth table for an expression with `!` (NOT), `*` (AND), `+` (OR) | expression | `(!x + y) * z + (!z * y * k)` → 16-row table (see `truth_table.png`) |
| `ex5.py` | Sierpinski carpet of depth n, also saved to `carpet.txt` | integer n | `2` → 9×9 carpet |

### Lab 02: Cryptography & strings

| Script | Task | Input |
|---|---|---|
| `ex1.py` | Two RSA moduli share a prime, so `gcd(k1, k2)` factors both. Prints the shared prime and the last 6 digits of the largest factor (`616467`) | none |
| `ex2.py` | Toy RSA (default `p=61, q=53, e=17`): encrypt / decrypt / round-trip check / new keys. Each UTF-8 byte is encrypted separately and zero-padded | interactive menu |
| `ex3.py` | Password strength: length 8–20, ≥1 lowercase, ≥2 uppercase, ≥2 digits, no echoes (`aa`), no ASCII sequences (`ab`, `12`). Finds the **minimum cost** to fix a password with DP (replace = 1, insert = 2, delete = 3) | a password |
| `ex4.py` | Shortest palindrome made by adding characters in front (`Hello` → `olleHello`) | a string |
| `ex5.py` | Breaks the Vigenère ciphertext `OOGNVMTNTCLUOGZSZSHTXAZGMOMEPKWDDQM` with Kasiski examination, index of coincidence and frequency analysis. The key `MATHEMATICS` gives *CONGRATULATIONS ON SOLVING THIS PROBLEM* | none |
| `graphs.py` | Bar charts of monogram frequencies and the top 10 tetragrams in a text | a text (≥ 4 letters) |
| `bonus/mastermind.py` | Terminal Mastermind: 4 pegs, 6 colours (`R G B Y O P`), 10 attempts. Auto mode (vs CPU) or Manual mode (2 players, hidden secret input) | interactive menu |
| `bonus/mastermind_gui.py` | The same game with a Tkinter GUI. Keyboard shortcuts: `R G B Y O P`, `Backspace`, `Enter` | GUI |

### Lab 03: Graphs & data analysis

| Script | Task | Input |
|---|---|---|
| `ex1.py` | Minimum number of semesters to finish `n` courses with prerequisites. Each semester takes every course that is unblocked; prints `-1` on a cycle | `n m`, then `m` lines `prev next` |
| `ex2.py` | Cheapest flight from `start` to `end` with at most `k` stops (Bellman-Ford limited to k+1 rounds) | `n m`, `m` lines `from to price`, then `start end k` |
| `ex3.py` | Social network from `matrix.txt`: most friends (3.1), ranking (3.2), shortest-path rating `Σ N/d` (3.3), influence (3.4), book-title topics (3.5), top 5 people to promote the book (3.6) | none (data files) |
| `ex4.py` | Tweets: top 10 hashtags (4.1), AFINN sentiment score per tweet written to `scores.txt` (4.2), top 10 positive/negative tweets (4.3) | none (data files) |

Example for `lab-03/ex2.py`:

```text
4 5
0 1 100
1 2 100
2 0 100
1 3 600
2 3 200
0 3 1        → 700   (0 → 1 → 3; with k = 2 the answer is 400 via 0 → 1 → 2 → 3)
```

---

## Notes

- `lab-01/ex4.py` evaluates the expression with `eval()`. Only give it trusted input.
- `lab-01/ex1.py` and `ex1-simple.py` both read **space-separated** values on a single line.
- `lab-03/ex3.py` and `ex4.py` find their data files relative to the script, so you can run them from any directory.
- Re-running `lab-01/ex5.py` or `lab-03/ex4.py` overwrites `carpet.txt` / `scores.txt`.
- `*.env` files are git-ignored (`lab-01/lab-work.txt.env` holds a private link to the lab-work document).
- `python_crash_course.txt` is a Python syntax reference (Learn X in Y minutes style). It is not meant to be run.
