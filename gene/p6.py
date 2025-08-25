# Simple English-to-Tamil dictionary
dictionary = {
    "apple": "ஆப்பிள்",
    "book": "புத்தகம்",
    "cat": "பூனை",
    "dog": "நாய்"
}

# List of words to translate
words = ["apple", "banana", "cat", "door", "dog"]

# Lazy translator generator
def lazy_translator(word_list):
    translations = (
        (word, dictionary.get(word)) for word in word_list
        if word in dictionary
    )
    for word, tamil in translations:
        yield word
        yield tamil

# Using the generator
for item in lazy_translator(words):
    print(item)
