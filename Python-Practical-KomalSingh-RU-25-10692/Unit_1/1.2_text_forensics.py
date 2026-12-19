# Name: Komal Singh
# ERP ID: RU-25-10692
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

uppercase = sum(ch.isupper() for ch in paragraph)
lowercase = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase characters:", uppercase)
print("Lowercase characters:", lowercase)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = [word for word in words if len(word) > 1 and word.lower() == word.lower()[::-1]]
print("Palindrome words:", palindrome_words if palindrome_words else "None")
print("Reversed words:", [word[::-1] for word in words])

# Mask email addresses and phone-like digit sequences in the preview.
masked = re.sub(r"([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})",
                r"\1***\2", paragraph)
masked = re.sub(r"\b(\d{2})\d{4,}(\d{2})\b", r"\1****\2", masked)
print("Masked preview:", masked)

rules = [
    len(password) >= 10,
    any(ch.islower() for ch in password) and any(ch.isupper() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    not any(ch.isspace() for ch in password)
]
rule_names = [
    "At least 10 characters",
    "Contains uppercase and lowercase letters",
    "Contains a digit",
    "Contains a symbol",
    "Contains no spaces"
]

print("\n--- PASSWORD POLICY REPORT ---")
for name, passed in zip(rule_names, rules):
    print(name + ":", "PASS" if passed else "FAIL")
score = sum(rules)
print("Password strength:", score, "/ 5")
if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Medium")
else:
    print("Strength: Weak")
