text="Dayananda Sagar University is located in Bangalore. It offers many courses in engineering and technology."

print("--- (a) Using Split() ---")
word_tokens_split=text.split()
sentence_tokens_split=text.split(".")
print("Word Tokens (split):",word_tokens_split)
print("Sentence Tokens (split):",[s.strip() for s in sentence_tokens_split if s.strip()!=""])


import re
print("\n---- (b) Using Regular Expressions ----")
word_tokens_regex = re.findall(r'\w+', text)   
sentence_tokens_regex = re.split(r'[.!?]', text)  
print("Word Tokens (RegEx):", word_tokens_regex)
print("Sentence Tokens (RegEx):", [s.strip() for s in sentence_tokens_regex if s.strip() != ""])


import nltk
nltk.download('wordnet')
print("\n---- (c) Using NLTK ----")
from nltk.tokenize import word_tokenize, sent_tokenize
word_tokens_nltk = word_tokenize(text)   
sentence_tokens_nltk = sent_tokenize(text)  
print("Word Tokens (NLTK):", word_tokens_nltk)
print("Sentence Tokens (NLTK):", sentence_tokens_nltk)


import spacy
print("\n---- (d) Using spaCy ----")
nlp = spacy.load("en_core_web_sm")
doc = nlp(text)
word_tokens_spacy = [token.text for token in doc]   # word-level
sentence_tokens_spacy = [sent.text.strip() for sent in doc.sents]  # sentence-level
print("Word Tokens (spaCy):", word_tokens_spacy)
print("Sentence Tokens (spaCy):", sentence_tokens_spacy)
