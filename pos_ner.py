import nltk
from nltk import pos_tag, word_tokenize, ne_chunk
from nltk.tree import Tree

sentence = "Barack Obama was the 44th President of the United States."

tokens = word_tokenize(sentence)
pos_tags = pos_tag(tokens)
print("POS Tags:", pos_tags)

ner_tree = ne_chunk(pos_tags)
print("\nNamed Entities:", ner_tree)

named_entities = []
for subtree in ner_tree:
    if isinstance(subtree, Tree):
        entity = " ".join([token for token, pos in subtree.leaves()])
        entity_type = subtree.label()
        named_entities.append((entity, entity_type))
print("\nExtracted Named Entities:", named_entities)

sample = nltk.corpus.treebank.tagged_sents()[0]
print("\nSample Treebank Sentence:", sample)
