import os
import joblib
from sklearn import pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

x=[ "hii","hello","how to reset password","cancel my subscription","great service"]
y=[ "greeting","greeting","question","complaint","praise"]

Pipeline=Pipeline([("vect",CountVectorizer()),("clf",MultinomialNB())])
Pipeline.fit(x,y)
os.makedirs("model/artifacts", exist_ok=True)
joblib.dump(Pipeline, "model/artifacts/vectorizer.pkl")
print("trained")


