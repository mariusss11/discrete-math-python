# Bonus: Mastermind (Terminal Version)
# Supports both Auto mode (computer generates secret code)
# and Manual mode (Player 1 enters secret code, Player 2 guesses).

import getpass
import random
import sys

COLORS = {
    "R": ("Red", "#e74c3c"),
    "G": ("Green", "#2ecc71"),
    "B": ("Blue", "#3498db"),
    "Y": ("Yellow", "#f1c40f"),
    "O": ("Orange", "#e67e22"),
    "P": ("Purple", "#9b59b6"),
}

COLOR_CODES = list(COLORS.keys())
CODE_LENGTH = 4
MAX_ATTEMPTS = 10


def generate_secret_code(length=CODE_LENGTH, allow_duplicates=True):
    """Randomly generates a secret code of color letters."""
    if allow_duplicates:
        return [random.choice(COLOR_CODES) for _ in range(length)]
    return random.sample(COLOR_CODES, length)


def evaluate_guess(secret, guess):
    """
    Deterministically computes Mastermind clues:
      - exact:     count of pegs with the right color in the right position (Black pegs)
      - misplaced: count of pegs with the right color in the wrong position (White pegs)
    Handles duplicate colors accurately.
    """
    exact = 0
    secret_remaining = {}
    guess_remaining = {}

    for s_peg, g_peg in zip(secret, guess):
        if s_peg == g_peg:
            exact += 1
        else:
            secret_remaining[s_peg] = secret_remaining.get(s_peg, 0) + 1
            guess_remaining[g_peg] = guess_remaining.get(g_peg, 0) + 1

    misplaced = 0
    for color, count in guess_remaining.items():
        misplaced += min(count, secret_remaining.get(color, 0))

    return exact, misplaced


def parse_code(raw_input, length=CODE_LENGTH):
    """
    Parses a user code such as 'RGBY' or 'R G B Y'.
    Returns a list of uppercase color codes, or raises ValueError if invalid.
    """
    cleaned = raw_input.upper().replace(",", " ").strip()
    if " " in cleaned:
        tokens = [tok for tok in cleaned.split() if tok]
    else:
        tokens = list(cleaned)

    if len(tokens) != length:
        raise ValueError(f"Code must contain exactly {length} colors (e.g., RGBY).")

    for tok in tokens:
        if tok not in COLORS:
            valid = ", ".join(COLOR_CODES)
            raise ValueError(f"Invalid color '{tok}'. Valid colors: {valid}.")

    return tokens


def format_pegs(exact, misplaced, length=CODE_LENGTH):
    """Formats deterministic clue pegs: B = exact match, W = color only, . = miss."""
    pegs = ["B"] * exact + ["W"] * misplaced + ["."] * (length - exact - misplaced)
    return " ".join(pegs)


def print_color_legend():
    legend = " | ".join(f"{code}={name}" for code, (name, _) in COLORS.items())
    print(f"Colors: {legend}")


def print_board(history):
    print()
    print("================ MASTERMIND BOARD ================")
    print(" #  | Guess       | Exact (B) | Color (W) | Clues")
    print("----+-------------+-----------+-----------+-------")
    for idx, (guess, exact, misplaced) in enumerate(history, start=1):
        guess_str = " ".join(guess)
        pegs_str = format_pegs(exact, misplaced)
        print(f" {idx:2d} | {guess_str:11s} |     {exact}     |     {misplaced}     | {pegs_str}")
    print("==================================================")


def prompt_secret_code_manual():
    """Prompts Player 1 to enter the secret code without displaying it on screen."""
    print()
    print("--- Manual Mode: Player 1 (Code Maker) ---")
    print_color_legend()
    print(f"Enter a {CODE_LENGTH}-color secret code (duplicates allowed, e.g. RGBY).")
    print("Input is hidden so Player 2 cannot see it.")

    while True:
        try:
            if sys.stdin.isatty():
                raw = getpass.getpass("Secret code: ")
            else:
                raw = input("Secret code: ")
            secret = parse_code(raw)
            print("\n" * 5)
            print("Secret code saved! Pass the keyboard to Player 2 (Code Breaker).")
            return secret
        except ValueError as err:
            print("Invalid code:", err)


def play_round(mode):
    if mode == "auto":
        secret = generate_secret_code()
        print()
        print("--- Auto Mode: Computer has chosen a secret code! ---")
    else:
        secret = prompt_secret_code_manual()

    print_color_legend()
    print(f"You have {MAX_ATTEMPTS} attempts to guess the {CODE_LENGTH}-color code.")
    print("Clues: B = right color & right position | W = right color, wrong position")
    print("Type 'quit' at any time to give up and reveal the code.")

    history = []

    for attempt in range(1, MAX_ATTEMPTS + 1):
        while True:
            raw = input(f"\nAttempt {attempt}/{MAX_ATTEMPTS} - Enter guess (e.g. RGBY): ").strip()
            if raw.lower() in ("quit", "exit", "q"):
                print("You gave up! The secret code was:", " ".join(secret))
                return

            try:
                guess = parse_code(raw)
                break
            except ValueError as err:
                print("Invalid guess:", err)

        exact, misplaced = evaluate_guess(secret, guess)
        history.append((guess, exact, misplaced))
        print_board(history)

        if exact == CODE_LENGTH:
            print(f"\nCONGRATULATIONS! You cracked the code {' '.join(secret)} in {attempt} attempt(s)!")
            return

    print(f"\nGAME OVER! Out of attempts. The secret code was: {' '.join(secret)}")


def print_rules():
    print()
    print("================ MASTERMIND RULES ================")
    print(f"- A secret code consists of {CODE_LENGTH} colored pegs (duplicates allowed).")
    print_color_legend()
    print(f"- The Code Breaker has {MAX_ATTEMPTS} attempts to guess the secret code.")
    print("- After each guess, deterministic clues are shown:")
    print("    * Exact (B): right color in the right position.")
    print("    * Color (W): right color in the wrong position.")
    print("- Modes:")
    print("    * Auto:   Computer chooses the secret code randomly.")
    print("    * Manual: Player 1 enters the secret code, Player 2 guesses it.")
    print("==================================================")


def main():
    while True:
        print()
        print("============================")
        print("        MASTERMIND")
        print("============================")
        print("1. Auto Mode (vs Computer)")
        print("2. Manual Mode (2 Players)")
        print("3. Rules")
        print("0. Exit")
        print("============================")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            play_round("auto")
        elif choice == "2":
            play_round("manual")
        elif choice == "3":
            print_rules()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option! Please choose 1, 2, 3, or 0.")


if __name__ == "__main__":
    main()
