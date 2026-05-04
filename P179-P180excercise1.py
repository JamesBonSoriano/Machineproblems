# Exercise 1: Word Frequency Dictionary

sentence = input("Enter a sentence: ")

# Convert the sentence to lowercase and split it into a list of words
# (This assumes spaces around punctuation like the comma in the example)
words = sentence.lower().split()

word_freq = {}

for word in words:
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

print("-------")
print(f"Word frequency dictionary: {word_freq}")