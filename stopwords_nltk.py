import nltk
from nltk.corpus import stopwords

nltk.download('stopwords')

stop_words = set(stopwords.words('english'))
print("Default number of NLTK stopwords:", len(stop_words))

stop_words.add("university")
print("'university' added to stopwords?", "university" in stop_words)

if "not" in stop_words:
    stop_words.remove("not")
print("'not' removed from stopwords?", "not" not in stop_words)

print("Sample stopwords after modification:", list(stop_words)[:15])
