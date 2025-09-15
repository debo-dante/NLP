from nltk.corpus import wordnet as wn

def synonyms_antonyms(word):

    synonyms = []
    antonyms = []
    for syn in wn.synsets(word):
        for lemma in syn.lemmas():
            synonyms.append(lemma.name())
            if lemma.antonyms():
                antonyms.append(lemma.antonyms()[0].name())
    return set(synonyms), set(antonyms)

print("Word: active")
print("Synonyms:", synonyms_antonyms("active")[0])
print("Antonyms:", synonyms_antonyms("active")[1])

words = ["happy", "fast", "strong", "intelligent", "bright"]
for w in words:
    syns, ants = synonyms_antonyms(w)
    print(f"\nWord: {w}")
    print("Synonyms:", syns)
    print("Antonyms:", ants)
