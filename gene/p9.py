import string

def word_by_word_speaker(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            # Remove punctuation using str.translate
            line = line.translate(str.maketrans('', '', string.punctuation))
            # Split into words
            words = line.split()
            for word in words:
                yield word

# Usage example (assuming you have 'paragraph.txt' file)
filename = 'paragraph.txt'
for word in word_by_word_speaker(filename):
    print(word)  # Simulate audio playback by printing each word
