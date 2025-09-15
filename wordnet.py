from nltk.corpus import wordnet as wn

word = "computer"

print("Synsets:", wn.synsets(word))

for syn in wn.synsets(word):
    print(f"\nSynset: {syn.name()}")
    print("Definition:", syn.definition())
    print("Examples:", syn.examples())

    for lemma in syn.lemmas():
        if lemma.antonyms():
            print("Antonyms:", [ant.name() for ant in lemma.antonyms()])

syn = wn.synsets(word)[0]  # Taking first sense
print("\nLemmas:", [lemma.name() for lemma in syn.lemmas()])
print("Hyponyms:", [h.name() for h in syn.hyponyms()])
print("Hypernyms:", [h.name() for h in syn.hypernyms()])
