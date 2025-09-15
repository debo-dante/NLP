from nltk import ngrams

text = "Dayananda Sagar University offers many engineering courses."
words = text.split()

print("Unigrams:", list(ngrams(words, 1)))

print("Bigrams:", list(ngrams(words, 2)))

print("Trigrams:", list(ngrams(words, 3)))
