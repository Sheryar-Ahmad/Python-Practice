def clean_name(name):
    if not name:
        return "Unknown"
    return name.strip().title()

def clean_age(age):
    try:
        age = int(age)
        if age < 0 or age > 120:
            return None
        return age
    except (ValueError, TypeError):
        return None

def clean_email(email):
    if not email or "@" not in email or "." not in email:
        return "invalid"
    return email.strip().lower()

def validate_records(raw_records):
    cleaned = []
    for record in raw_records:
        name = clean_name(record.get("name"))
        age = clean_age(record.get("age"))
        email = clean_email(record.get("email"))

        if age is None:
            continue

        cleaned.append({
            "name": name,
            "age": age,
            "email": email
        })
    return cleaned

def show_cleaned(records):
    print("\n--- CLEANED RECORDS ---")
    for r in records:
        print(f"{r['name']:<12} | {r['age']:<3} | {r['email']}")
    print("-----------------------\n")


if __name__ == "__main__":
    raw_data = [
        {"name": "  ali ahmed ", "age": "22", "email": "ALI@EXAMPLE.COM"},
        {"name": "sara", "age": "abc", "email": "sara@mail.com"},
        {"name": "", "age": "30", "email": "noemail"},
        {"name": "john", "age": -5, "email": "john@test.com"},
        {"name": "Mia", "age": "19", "email": "mia@site.org"},
        {"name": "zara", "age": "150", "email": "zara@web.com"}
    ]

    cleaned = validate_records(raw_data)
    show_cleaned(cleaned)
