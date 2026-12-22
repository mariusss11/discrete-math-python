# Problem 3: Check password (no external or standard libraries used)
#
# A password is considered Strong if:
# - Length: at least 8 characters and at most 20 characters.
# - Diversity: at least 1 [a-z], 2 [A-Z], and 2 [0-9].
# - No Echoes: no two identical characters in a row (e.g., "aa" is invalid).
# - No Sequences: no two consecutive characters sequential in ASCII order
#   (e.g., "ab", "12", "YZ" are invalid).
#
# Operation costs:
# - Replace: Cost 1
# - Insert:  Cost 2
# - Delete:  Cost 3

MIN_LEN = 8
MAX_LEN = 20

REQ_LOWER = 1
REQ_UPPER = 2
REQ_DIGIT = 2

REPLACE_COST = 1
INSERT_COST = 2
DELETE_COST = 3


def check_echoes(first_char, second_char):
    return ord(first_char) == ord(second_char)


def check_sequences(first_char, second_char):
    return ord(first_char) + 1 == ord(second_char)


def is_invalid_pair(first_char, second_char):
    return check_echoes(first_char, second_char) or check_sequences(first_char, second_char)


def char_class(ch):
    if "a" <= ch <= "z":
        return 0
    if "A" <= ch <= "Z":
        return 1
    if "0" <= ch <= "9":
        return 2
    return -1


def add_class(low, up, dig, cls):
    if cls == 0 and low < REQ_LOWER:
        low += 1
    elif cls == 1 and up < REQ_UPPER:
        up += 1
    elif cls == 2 and dig < REQ_DIGIT:
        dig += 1
    return low, up, dig


def wildcard_next_counts(low, up, dig):
    """
    A newly inserted or replaced character can always be chosen safely
    (at least 10 digits and 26 letters exist, while at most 4 characters
    can conflict with left/right neighbors) to satisfy any still-missing class.
    """
    options = []
    if low < REQ_LOWER:
        options.append((low + 1, up, dig))
    if up < REQ_UPPER:
        options.append((low, up + 1, dig))
    if dig < REQ_DIGIT:
        options.append((low, up, dig + 1))
    if not options:
        options.append((low, up, dig))
    return options


def min_password_cost(passwd):
    """
    Computes the exact minimum cost to transform `passwd` into a strong password
    using Dynamic Programming.

    State: (length, low, up, dig, last_char) -> minimum cost
      - length: current length of the transformed password (0..20)
      - low, up, dig: capped counts of lowercase (0..1), uppercase (0..2), digits (0..2)
      - last_char: None if the transformed prefix is empty or ends with a safe
                   wildcard (inserted/replaced char), otherwise the last kept
                   original character if it can still conflict with a future char.
    """
    n = len(passwd)

    # Precompute suffix character sets so we can forget last_char as soon as
    # it can no longer form an echo or ASCII sequence with any remaining char.
    suffix_chars = [set() for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        suffix_chars[i] = suffix_chars[i + 1] | {passwd[i]}

    def normalize_last(ch, next_idx):
        if ch is None:
            return None
        future = suffix_chars[next_idx]
        if ch in future or chr(ord(ch) + 1) in future:
            return ch
        return None

    def update(table, state, cost):
        prev = table.get(state)
        if prev is None or cost < prev:
            table[state] = cost

    dp = {(0, 0, 0, 0, None): 0}

    for i in range(n):
        ch = passwd[i]
        cls = char_class(ch)
        next_idx = i + 1
        norm_ch = normalize_last(ch, next_idx)
        next_dp = {}

        for (length, low, up, dig, last_char), cost in dp.items():
            # 1. Delete passwd[i] (cost 3)
            norm_prev = normalize_last(last_char, next_idx)
            update(next_dp, (length, low, up, dig, norm_prev), cost + DELETE_COST)

            # 2. Keep passwd[i] (cost 0), if length < 20 and no conflict with last_char
            if length < MAX_LEN:
                if last_char is None or not is_invalid_pair(last_char, ch):
                    nlow, nup, ndig = add_class(low, up, dig, cls)
                    update(next_dp, (length + 1, nlow, nup, ndig, norm_ch), cost)

                # 3. Replace passwd[i] with a safe wildcard (cost 1)
                for nlow, nup, ndig in wildcard_next_counts(low, up, dig):
                    update(next_dp, (length + 1, nlow, nup, ndig, None), cost + REPLACE_COST)

            # 4. Insert 1 safe wildcard right before passwd[i], then keep passwd[i] (cost 2)
            # Only needed mid-string when last_char conflicts with passwd[i];
            # all other inserts can equivalently happen at the end.
            if (
                length + 2 <= MAX_LEN
                and last_char is not None
                and is_invalid_pair(last_char, ch)
            ):
                klow, kup, kdig = add_class(low, up, dig, cls)
                for nlow, nup, ndig in wildcard_next_counts(klow, kup, kdig):
                    update(next_dp, (length + 2, nlow, nup, ndig, norm_ch), cost + INSERT_COST)

        # Prune states strictly dominated by an equal-or-cheaper last_char=None state
        pruned_dp = {}
        for state, cost in next_dp.items():
            length, low, up, dig, last_char = state
            if last_char is not None:
                none_cost = next_dp.get((length, low, up, dig, None))
                if none_cost is not None and none_cost <= cost:
                    continue
            pruned_dp[state] = cost

        dp = pruned_dp

    # Finalize: insert any remaining needed characters at the end
    best_cost = None
    for (length, low, up, dig, _), cost in dp.items():
        missing_types = (REQ_LOWER - low) + (REQ_UPPER - up) + (REQ_DIGIT - dig)
        missing_len = max(0, MIN_LEN - length)
        inserts_needed = max(missing_len, missing_types)

        if length + inserts_needed <= MAX_LEN:
            total = cost + inserts_needed * INSERT_COST
            if best_cost is None or total < best_cost:
                best_cost = total

    return best_cost


def analyze_password(passwd):
    length = len(passwd)
    no_of_lowercase = 0
    no_of_uppercase = 0
    no_of_digits = 0
    no_of_echoes = 0
    no_of_sequences = 0

    for char in passwd:
        if "a" <= char <= "z":
            no_of_lowercase += 1
        elif "A" <= char <= "Z":
            no_of_uppercase += 1
        elif "0" <= char <= "9":
            no_of_digits += 1

    for i in range(length - 1):
        if check_echoes(passwd[i], passwd[i + 1]):
            no_of_echoes += 1
        elif check_sequences(passwd[i], passwd[i + 1]):
            no_of_sequences += 1

    return {
        "length": length,
        "lowercase": no_of_lowercase,
        "uppercase": no_of_uppercase,
        "digits": no_of_digits,
        "echoes": no_of_echoes,
        "sequences": no_of_sequences,
    }


def main():
    passwd = input("Enter password: ")
    info = analyze_password(passwd)
    cost = min_password_cost(passwd)

    print()
    print("================================")
    print("Password analysis:")
    print("Password:  ", passwd)
    print("Length:    ", info["length"])
    print("Lowercase: ", info["lowercase"])
    print("Uppercase: ", info["uppercase"])
    print("Digits:    ", info["digits"])
    print("Echoes:    ", info["echoes"])
    print("Sequences: ", info["sequences"])
    print("================================")
    print("Minimum cost:", cost)


if __name__ == "__main__":
    main()
