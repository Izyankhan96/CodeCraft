import random
import string

# SystemRandom gets its randomness from the computer's operating system.
# The normal random functions can be predicted, so they aren't safe for passwords.
rng = random.SystemRandom()

SYMBOLS = "!@#$%^&*?-_+="
MIN_LENGTH = 4
MAX_LENGTH = 64


def make_password(length, groups):
    """Make a password with at least one character from every group."""
    characters = []
    for group in groups:
        characters.append(rng.choice(group))
    everything = "".join(groups)
    while len(characters) < length:
        characters.append(rng.choice(everything))
    # Shuffle so the guaranteed characters aren't always at the start.
    rng.shuffle(characters)
    return "".join(characters)


def check_strength(password):
    """Rate a password as Weak, Okay or Strong."""
    if len(password) < 8:
        return "Weak"
    # One point for each type of character used.
    score = 0
    for group in [string.ascii_lowercase, string.ascii_uppercase, string.digits]:
        if any(character in group for character in password):
            score += 1
    if any(not character.isalnum() for character in password):
        score += 1
    # One point for each length the password reaches.
    for length in [8, 12, 16]:
        if len(password) >= length:
            score += 1
    if score <= 3:
        return "Weak"
    if score <= 5:
        return "Okay"
    return "Strong"


def ask_yes_no(question):
    """Keep asking until the answer is yes or no. Returns True for yes."""
    while True:
        answer = input(question).strip().lower()
        if answer in ["y", "yes"]:
            return True
        if answer in ["n", "no"]:
            return False
        print("Please type yes or no.")


def ask_length():
    """Keep asking until the length is a number in the allowed range."""
    while True:
        answer = input(f"How long should it be? ({MIN_LENGTH}-{MAX_LENGTH}) : ").strip()
        if answer.isdecimal() and MIN_LENGTH <= int(answer) <= MAX_LENGTH:
            return int(answer)
        print(f"Please type a number from {MIN_LENGTH} to {MAX_LENGTH}.")


def ask_groups():
    """Ask which character types to use. At least one has to be picked."""
    while True:
        groups = []
        if ask_yes_no("Use lowercase letters? (yes/no) : "):
            groups.append(string.ascii_lowercase)
        if ask_yes_no("Use uppercase letters? (yes/no) : "):
            groups.append(string.ascii_uppercase)
        if ask_yes_no("Use numbers? (yes/no) : "):
            groups.append(string.digits)
        if ask_yes_no("Use symbols? (yes/no) : "):
            groups.append(SYMBOLS)
        if groups:
            return groups
        print("You need to pick at least one type. Let's try again.")


def pick_level():
    """Show the levels and keep asking until one is picked by number or name."""
    levels = ["Easy", "Medium", "Hard", "Custom"]
    details = [
        "8 characters: lowercase and numbers",
        "12 characters: lowercase, uppercase and numbers",
        "16 characters: lowercase, uppercase, numbers and symbols",
        "you choose the length and characters",
    ]
    for number, level in enumerate(levels, start=1):
        print(f"{number} {level} ({details[number - 1]})")
    while True:
        answer = input("Pick a level : ").strip()
        if answer.isdecimal() and 1 <= int(answer) <= len(levels):
            return levels[int(answer) - 1]
        if answer.title() in levels:
            return answer.title()
        print("That level isn't on the list. Please try again.")


def main():
    print("Welcome to Password Generator #2!")
    while True:
        level = pick_level()
        if level == "Easy":
            length = 8
            groups = [string.ascii_lowercase, string.digits]
        elif level == "Medium":
            length = 12
            groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits]
        elif level == "Hard":
            length = 16
            groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits, SYMBOLS]
        else:
            length = ask_length()
            groups = ask_groups()

        password = make_password(length, groups)
        print(f"Your password is: {password}")
        print(f"Strength: {check_strength(password)}")

        if not ask_yes_no("Generate another? (yes/no) : "):
            print("Thanks for using Password Generator #2!")
            break


if __name__ == "__main__":
    main()
