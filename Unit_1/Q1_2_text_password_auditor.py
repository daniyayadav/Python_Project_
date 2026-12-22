# Name: Daniya Yadav
# Roll Number: RU-25-10441

import re

text = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\\b[\\w']+\\b", text)
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
counts = {
    "uppercase": sum(c.isupper() for c in text),
    "lowercase": sum(c.islower() for c in text),
    "digits": sum(c.isdigit() for c in text),
    "special symbols": sum(not c.isalnum() and not c.isspace() for c in text),
    "spaces": sum(c.isspace() for c in text)
}
palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
reversed_words = [w[::-1] for w in words]

print("\\nTEXT FORENSICS REPORT")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Character count:", len(text))
for label, count in counts.items():
    print(f"{label.title()}: {count}")
print("Palindrome words:", palindromes or "None")
print("Reversed words:", reversed_words)
print("Masked preview:", text[:3] + "*" * max(0, len(text) - 6) + text[-3:] if len(text) > 6 else "*" * len(text))

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
print("\\nPASSWORD POLICY")
labels = ["At least 10 characters", "Mixed uppercase and lowercase", "Contains a digit",
          "Contains a symbol", "Contains no spaces"]
for label, passed in zip(labels, rules):
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
score = sum(rules)
strength = "Strong" if score == 5 else "Moderate" if score >= 3 else "Weak"
print(f"Strength score: {score}/5 ({strength})")
