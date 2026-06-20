import spacy 
from textblob import TextBlob

with open("Text.txt") as file:
  text = file.read()

nlp = spacy.load("en_core_web_sm")

doc = nlp(text)

for sent in doc.sents:
  sentiment = TextBlob(sent.text)
  print(sentiment.sentiment)
