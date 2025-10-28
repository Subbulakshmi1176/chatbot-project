import json, random
import nltk
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import numpy as np

# Ensure NLTK resources (first run)
nltk.download('punkt', quiet=True)
nltk.download('wordnet', quiet=True)

lemmatizer = WordNetLemmatizer()

# Load intents
with open('intents.json', 'r') as f:
    data = json.load(f)

words, classes, documents = [], [], []
ignore_letters = ['?', '!', '.', ',']

for intent in data['intents']:
    for pattern in intent['patterns']:
        tokens = nltk.word_tokenize(pattern)
        words.extend(tokens)
        documents.append((tokens, intent['tag']))
    if intent['tag'] not in classes:
        classes.append(intent['tag'])

words = [lemmatizer.lemmatize(w.lower()) for w in words if w not in ignore_letters]
words = sorted(set(words))
classes = sorted(set(classes))

# Prepare corpus and labels
corpus = [' '.join([lemmatizer.lemmatize(w.lower()) for w in doc[0]]) for doc in documents]
y = np.array([classes.index(doc[1]) for doc in documents])

# Vectorize
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(corpus).toarray()

# Train model
model = MultinomialNB()
model.fit(X, y)

def chatbot_response(text):
    tokens = nltk.word_tokenize(text)
    tokens = [lemmatizer.lemmatize(t.lower()) for t in tokens]
    X_input = vectorizer.transform([' '.join(tokens)]).toarray()
    pred = model.predict(X_input)[0]
    tag = classes[pred]
    for intent in data['intents']:
        if intent['tag'] == tag:
            return random.choice(intent['responses'])
    return "Sorry, I don't understand."

if __name__ == "__main__":
    print("Chatbot: Hi! Type 'quit' to exit.")
    while True:
        msg = input("You: ")
        if msg.lower() in ['quit', 'exit']:
            print("Chatbot: Bye!")
            break
        print("Chatbot:", chatbot_response(msg))

