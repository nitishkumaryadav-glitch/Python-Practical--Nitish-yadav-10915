text = input("Enter a paragraph: ")
password = input("Enter password: ")

words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

print("\n--- Text Report ---")
print("Word Count:", len(words))
print("Sentence Count:", sentences)
print("Character Count:", len(text))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Spaces:", text.count(" "))

print("Palindrome Words:",
      [w for w in words if w.lower().strip(".,!?") ==
       w.lower().strip(".,!?")[::-1]])

print("Reversed Text:", text[::-1])

print("\n--- Password Audit ---")

score = 0

if len(password) >= 10:
    score += 1
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
if " " not in password:
    score += 1

print("Password Strength:", score, "/5")