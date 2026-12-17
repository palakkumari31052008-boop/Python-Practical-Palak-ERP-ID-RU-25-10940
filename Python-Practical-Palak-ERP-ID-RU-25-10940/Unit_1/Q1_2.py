# Name: Palak Kumari
# ERP ID: RU-25-10940
# Unit: 1
# Question Number: 1.2

def analyze_text(text):
    words = text.split()
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]

    upper = sum(ch.isupper() for ch in text)
    lower = sum(ch.islower() for ch in text)
    digits = sum(ch.isdigit() for ch in text)
    spaces = sum(ch.isspace() for ch in text)
    special = sum(not ch.isalnum() and not ch.isspace() for ch in text)

    palindrome_words = [word for word in words
                        if len(word.strip(".,!?;:")) > 1
                        and word.strip(".,!?;:").lower() ==
                        word.strip(".,!?;:").lower()[::-1]]

    reversed_words = [word[::-1] for word in words]

    print("\n----- TEXT FORENSICS REPORT -----")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Character count:", len(text))
    print("Uppercase:", upper)
    print("Lowercase:", lower)
    print("Digits:", digits)
    print("Special symbols:", special)
    print("Spaces:", spaces)
    print("Palindrome words:", palindrome_words)
    print("Reversed words:", reversed_words)
    print("Masked preview:", text[:3] + "*" * max(0, len(text) - 6) + text[-3:] if len(text) > 6 else "*" * len(text))


def check_password(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password)
    }

    print("\n----- PASSWORD POLICY REPORT -----")
    score = 0
    for rule, passed in rules.items():
        print(rule + ":", "Passed" if passed else "Failed")
        if passed:
            score += 1

    print("Password strength:", score, "/ 5")


paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

analyze_text(paragraph)
check_password(password)
