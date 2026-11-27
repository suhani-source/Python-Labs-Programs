books = ("Python", "Java", "C++", "HTML", "SQL")

print("Book Collection:", books)

print("First Book:", books[0])
print("Last Book:", books[-1])
print("Total Books:", len(books))

new_books = ("Data Science", "Machine Learning")

combined_books = books + new_books

print("Combined Tuple:", combined_books)

book_set = set(books)

print("Book Set:", book_set)

book_set.add("Artificial Intelligence")

print("After Adding:", book_set)

book_set.remove("Java")

print("After Removing:", book_set)

print("Is Python Available?", "Python" in book_set)