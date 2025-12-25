import copy

# ==============================
# 1. DATA STRUCTURE (Nested Dictionary)
# ==============================

library = {
    101: {"title": "Python Basics", "author": "Guido", "copies": 5},
    102: {"title": "Data Structures", "author": "Mark", "copies": 3}
}

print("\nInitial Library:")
print(library)

# ==============================
# 2. DICTIONARY METHODS
# ==============================

# Add a new book
library[103] = {"title": "AI Fundamentals", "author": "Andrew", "copies": 4}

# Update copies
library[101]["copies"] += 1

# Safe access using get()
print("\nSearching Book ID 104:")
print(library.get(104, "Book not found"))

# Remove a book using pop()
library.pop(102)

print("\nLibrary after add, update, remove:")
print(library)

# ==============================
# 3. DICTIONARY COMPREHENSION
# ==============================

available_books = {
    book_id: info["title"]
    for book_id, info in library.items()
    if info["copies"] > 0
}

print("\nAvailable Books (Dictionary Comprehension):")
print(available_books)

# ==============================
# 4. CHOOSING RIGHT DATA STRUCTURE
# ==============================
# Dictionary chosen for fast lookup using Book ID (immutable)

# ==============================
# 5. DATA STRUCTURE COMPARISON
# ==============================

print("\nData Structure Comparison:")
print("Book ID 101 in dictionary:", 101 in library)

book_ids_list = [101, 102, 103]
print("Book ID 101 in list:", 101 in book_ids_list)

# ==============================
# 6. MEMORY BEHAVIOR (REFERENCE SHARING)
# ==============================

backup_library = library
backup_library[101]["copies"] = 0

print("\nMemory Behavior Example:")
print("Original library copies after backup change:", library[101]["copies"])

# ==============================
# 7. MUTABLE VS IMMUTABLE
# ==============================

# Immutable example
book_id = 101
book_id = 105   # new object created

# Mutable example
library[101]["author"] = "Guido van Rossum"

print("\nMutable vs Immutable:")
print("Updated author:", library[101]["author"])

# ==============================
# 8. COPYING OBJECTS
# ==============================

library_copy = library.copy()

# ==============================
# 9. SHALLOW COPY
# ==============================

shallow_backup = copy.copy(library)
shallow_backup[101]["copies"] = 99

print("\nShallow Copy Effect:")
print("Original copies after shallow copy change:", library[101]["copies"])

# ==============================
# 10. DEEP COPY
# ==============================

deep_backup = copy.deepcopy(library)
deep_backup[101]["copies"] = 10

print("\nDeep Copy Effect:")
print("Original copies after deep copy change:", library[101]["copies"])

# ==============================
# FINAL DISPLAY
# ==============================

print("\nFinal Data:")
print("Original Library:", library)
print("Shallow Backup:", shallow_backup)
print("Deep Backup:", deep_backup)
