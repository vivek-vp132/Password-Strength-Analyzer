import re

print("=" * 50)
print("        PASSWORD STRENGTH ANALYZER")
print("=" * 50)

password = input("\nEnter Password: ")

score = 0
suggestions = []

# Check length
if len(password) >= 8:
    score += 1
else:
    suggestions.append("Use at least 8 characters")

# Check uppercase letters
if re.search(r"[A-Z]", password):
    score += 1
else:
    suggestions.append("Add uppercase letters")

# Check lowercase letters
if re.search(r"[a-z]", password):
    score += 1
else:
    suggestions.append("Add lowercase letters")

# Check numbers
if re.search(r"[0-9]", password):
    score += 1
else:
    suggestions.append("Add numbers")

# Check special characters
if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
    score += 1
else:
    suggestions.append("Add special characters")

# Display results
print("\n" + "=" * 50)
print("           PASSWORD ANALYSIS")
print("=" * 50)
print("Password Length :", len(password))
print("Security Score  :", score, "/5")

if score <= 2:
    print("Strength        : Weak")
elif score <= 4:
    print("Strength        : Medium")
else:
    print("Strength        : Strong")

# Suggestions
if suggestions:
    print("\nSuggestions to Improve Password:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("\nExcellent! Your password is strong.")

print("\nThank you for using Password Strength Analyzer!")
