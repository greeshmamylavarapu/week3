from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
sentences=["I like AI"
           "I like BI"]
a=TfidfVectorizer()
b=a.fit_transform(sentences)
output=cosine_similarity(b[5],b[1])
print("Similarity Score:",output)