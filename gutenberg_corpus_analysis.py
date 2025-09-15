import nltk
from nltk.corpus import gutenberg
from nltk.probability import FreqDist

nltk.download('gutenberg')

words = gutenberg.words('austen-emma.txt')

total_words = len(words)
print("Total number of words in the corpus:", total_words)

unique_words = len(set(words))
print("Number of unique words in the corpus:", unique_words)

fdist = FreqDist(words)
most_common_10 = fdist.most_common(10)
print("Top 10 most frequent words and their counts:")
for word, count in most_common_10:
    print(f"{word}: {count}")
