from gensim.parsing.preprocessing import STOPWORDS

gensim_stopwords = set(STOPWORDS)
print("Default number of Gensim stopwords:", len(gensim_stopwords))

gensim_stopwords = gensim_stopwords.union({"university"})
print("'university' added to Gensim stopwords?", "university" in gensim_stopwords)

gensim_stopwords = gensim_stopwords.difference({"not"})
print("'not' removed from Gensim stopwords?", "not" not in gensim_stopwords)

print("Sample stopwords after modification:", list(gensim_stopwords)[:15])
