from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
text="Welcome to the class"
a=word_tokenize(text)
b=set(stopwords.words('English'))
c=[]
for i in a:
    if i.lower() not in b:
        c.append(1)
print(c)