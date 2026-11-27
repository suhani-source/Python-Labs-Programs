sentence = input("Enter a sentence: ")

position = int(input("Enter character position: "))
start = int(input("Enter starting index: "))
end = int(input("Enter ending index: "))

word = input("Enter word to replace: ")
new_word = input("Enter new word: ")

print("\nOriginal Sentence:", sentence)

if 0 <= position < len(sentence):
    print("Character at position:", sentence[position])
else:
    print("Invalid Position")

print("Sliced Sentence:", sentence[start:end])
print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Replaced Sentence:", sentence.replace(word, new_word))
print("Word Found at Index:", sentence.find(word))
print("Length:", len(sentence))