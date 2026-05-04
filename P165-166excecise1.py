# Exercise 1: Find unique words in a sentence

sentence = input("Enter a sentence: ")

# Convert to lowercase to treat words like 'It' and 'it' equally,
# then split the sentence into a list of words.
words = sentence.lower().split()

# Convert the list to a set to remove duplicates
unique_words = set(words)

print(f"Number of unique words: {len(unique_words)}")
print(f"Unique words are: {unique_words}")