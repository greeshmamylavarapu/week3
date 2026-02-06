from transformers import AutoTokenizer
text="Welcome to class"
a=AutoTokenizer.from_pretrained("bert_based_uncased")
b=a.tokenize(text)
c=a.convert_token_to_ids(b)
print("Token",b)
print("Vectors",c)