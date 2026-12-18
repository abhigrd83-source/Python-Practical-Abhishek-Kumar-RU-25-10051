# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [part for part in re.split(r"[.!?]+", paragraph) if part.strip()]

uppercase = sum(char.isupper() for char in paragraph)
lowercase = sum(char.islower() for char in paragraph)
digits = sum(char.isdigit() for char in paragraph)
spaces = sum(char.isspace() for char in paragraph)
special_symbols = sum(not char.isalnum() and not char.isspace() for char in paragraph)

print("\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase characters:", uppercase)
print("Lowercase characters:", lowercase)
print("Digits:", digits)
print("Special symbols:", special_symbols)
print("Spaces:", spaces)

palindrome_words = [word for word in words if len(word) > 1 and word.lower() == word.lower()[::-1]]
reversed_words = [word[::-1] for word in words]
print("Palindrome words:", palindrome_words)
print("Reversed words:", reversed_words)

# Mask email addresses and phone-like digit sequences in the preview.
masked_preview = paragraph
masked_preview = re.sub(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    lambda match: match.group(0)[:2] + "***" + match.group(0)[match.group(0).find("@"):],
    masked_preview
)
masked_preview = re.sub(
    r"\b\d{10}\b",
    lambda match: match.group(0)[:2] + "******" + match.group(0)[-2:],
    masked_preview
)
print("Masked preview:", masked_preview[:200])

rules = [
    len(password) >= 10,
    any(char.islower() for char in password) and any(char.isupper() for char in password),
    any(char.isdigit() for char in password),
    any(not char.isalnum() and not char.isspace() for char in password),
    not any(char.isspace() for char in password)
]
rule_names = [
    "Length is at least 10",
    "Contains uppercase and lowercase letters",
    "Contains a digit",
    "Contains a special symbol",
    "Contains no spaces"
]

print("\n--- PASSWORD POLICY REPORT ---")
for name, result in zip(rule_names, rules):
    print(name + ":", "PASS" if result else "FAIL")
print("Password strength score:", sum(rules), "/ 5")
