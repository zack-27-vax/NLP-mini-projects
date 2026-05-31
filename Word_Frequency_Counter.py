import nltk
from nltk.corpus import stopwords
from collections import Counter


# Finding common words using Counter:

# making sure that we have no stoprwords or digits, to have a usable text
with open("Python_for_NLP/Projects/Text_clearer/messy_text.txt", "r") as file:
  text = file.read()

tokenized_w = nltk.word_tokenize(text)

stop_w = set(stopwords.words('english'))

clean_text = []

for token in tokenized_w:
  if token.isalpha() and token not in stop_w:
    clean_text.append(token.lower())

word_freq = Counter(clean_text)

print(word_freq.most_common(10))


# *********************************************************
# Finding common words using Dictionaries:

tokenized_w2 = nltk.word_tokenize("NLTK is a loading platform, for building python programs to work with human language data. Is python a programming languag? python's free!")

stop_w = set(stopwords.words('english'))

word_freq2 = {}

for token in tokenized_w2:

  if token.isalpha() and token not in stop_w:
    if token in word_freq2:
      word_freq2[token] += 1
    else:
      word_freq2[token] = 1

print(word_freq2)