sentence = input("Enter a sentence: ")

words = sentence.split()
vowels = 0
consonants = 0
digits = 0

for ch in sentence:
    if ch.lower() in "aeiou":
        vowels += 1

    elif ch.isalpha():
        consonants += 1

    elif ch.isdigit():
        digits += 1

print("\nTotal Words:", len(words))
print("Total Vowels:", vowels)
print("Total Consonants:", consonants)
print("Total Digits:", digits)