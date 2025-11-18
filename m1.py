from nltk.stem import PorterStemmer
stemmer=PorterStemmer()
words=["jumping","jumped","running","runner"]
stemmed_words=[stemmer.stem(words)for words in words]
print(stemmed_words)
from nltk.stem import WordNetLemmatizer
lemmatizer=WordNetLemmatizer()
words=["jumping","jumped","running","runner"]
lemmatized_words=[lemmatizer.lemmatize(word,pos='v')for word in words]
print(lemmatized_words)