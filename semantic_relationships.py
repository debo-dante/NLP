from nltk.corpus import wordnet as wn

text_words = ["dog", "cat", "garden"]

for w1 in text_words:
    for w2 in text_words:
        if w1 != w2:
            syn1 = wn.synsets(w1)[0]
            syn2 = wn.synsets(w2)[0]
            similarity = syn1.wup_similarity(syn2)
            print(f"Similarity between {w1} and {w2}: {similarity}")
