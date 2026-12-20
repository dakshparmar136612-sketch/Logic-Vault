"""rooms.py - user-defined module with the four room functions (Version 1)."""
import random

PENALTY = 10
CLUE_FILE = "clues.txt"
BUILT_IN_CLUES = ("key door key lamp door key", "moon star moon sun star moon cloud")
RIGHT_TRIPLES = ((3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29))


def attempt(player, check, last=False):
    """Ask for answers until correct. Return True if solved, False if the player typed quit."""
    while True:
        answer = input(">> ").strip()
        if answer.lower() == "quit":
            return False
        try:
            correct = check(answer)
        except ValueError:
            print(f"Invalid input. {PENALTY}-second penalty.")
            player.add_penalty(PENALTY)
            continue
        if correct:
            if not last:
                print("Door opened!")
            return True
        print(f"Wrong. {PENALTY}-second penalty.")
        player.add_penalty(PENALTY)


# ---------- Room 1 ----------
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def next_prime(n):
    candidate = n + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate


def room_prime(player):
    number = random.randint(10, 90)
    answer = next_prime(number)
    print(f"\nROOM 1: Enter the next prime number after {number}.")
    return attempt(player, lambda text: int(text) == answer)


# ---------- Room 2 ----------
def room_fibonacci(player):
    a, b = random.randint(1, 9), random.randint(1, 9)
    terms = [a, b]
    while len(terms) < 7:                      # loop builds the sequence
        terms.append(terms[-1] + terms[-2])
    shown = ", ".join(str(t) for t in terms[:6])
    print(f"\nROOM 2: {shown}, ?")
    return attempt(player, lambda text: int(text) == terms[6])


# ---------- Room 3 ----------
def is_right_angled(sides):
    a, b, c = sorted(sides)
    return a * a + b * b == c * c


def room_triangle(player):
    base = random.choice(RIGHT_TRIPLES)
    k = random.randint(1, 3)
    right = tuple(k * side for side in base)
    options = [right]
    while len(options) < 3:
        sides = tuple(sorted(random.randint(3, max(right)) for _ in range(3)))
        if sides[0] + sides[1] > sides[2] and not is_right_angled(sides) and sides not in options:
            options.append(sides)
    random.shuffle(options)
    letters = ("A", "B", "C")
    correct = letters[options.index(right)]
    print("\nROOM 3: Which is a right-angled triangle?")
    print("   ".join(f"{l}. {o}" for l, o in zip(letters, options)))

    def check(text):
        if text.upper() not in letters:
            raise ValueError
        return text.upper() == correct

    return attempt(player, check)


# ---------- Room 4 ----------
def word_counts(line):
    counts = {}
    for word in line.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def triple_word(line):
    """Return the word that appears exactly 3 times, or None if there is not exactly one."""
    found = [w for w, c in word_counts(line).items() if c == 3]
    return found[0] if len(found) == 1 else None


def read_clues():
    try:
        with open(CLUE_FILE, "r", encoding="utf-8") as f:
            lines = [ln.strip() for ln in f if ln.strip()]
    except (FileNotFoundError, OSError):
        print(f"(Clue file '{CLUE_FILE}' not found - using built-in clues.)")
        lines = list(BUILT_IN_CLUES)
    good = [ln for ln in lines if triple_word(ln) is not None]
    return good if good else list(BUILT_IN_CLUES)


def room_secret_file(player):
    line = random.choice(read_clues())
    answer = triple_word(line)
    print(f"\nROOM 4: The file contains: {line}")
    print("Which word appears exactly three times?")

    def check(text):
        if text == "":
            raise ValueError
        return text.lower() == answer

    return attempt(player, check, last=True)
