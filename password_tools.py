import random
import string

def generate_password(length=12, use_symbols=True):
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation if use_symbols else ""

    all_chars = letters + digits + symbols

    if length < 4:
        return "Error: Password length must be at least 4."

    password = []
    password.append(random.choice(string.ascii_lowercase))
    password.append(random.choice(string.ascii_uppercase))
    password.append(random.choice(string.digits))
    if use_symbols:
        password.append(random.choice(string.punctuation))

    for _ in range(length - len(password)):
        password.append(random.choice(all_chars))

    random.shuffle(password)
    return "".join(password)

def check_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

def mask_password(password):
    if len(password) <= 2:
        return "*" * len(password)
    return password[0] + "*" * (len(password) - 2) + password[-1]


if __name__ == "__main__":
    p1 = generate_password(10, True)
    p2 = generate_password(8, False)
    p3 = generate_password(16, True)

    print("Generated Passwords:")
    print("  1:", p1, "| Strength:", check_strength(p1))
    print("  2:", p2, "| Strength:", check_strength(p2))
    print("  3:", p3, "| Strength:", check_strength(p3))

    print("\nMasked view:")
    print("  p3 masked:", mask_password(p3))

    print("\nTesting weak password:")
    print("  'abc123' ->", check_strength("abc123"))
