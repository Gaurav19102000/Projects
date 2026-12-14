text = "I love Generative AI"

tokens = text.split()

print(tokens)

#creating vocablary
tokens = ["I", "love", "Generative", "AI"]

vocabulary = {}

for index, characters in enumerate(tokens):
    vocabulary[characters] = index

print(vocabulary)

#convert token to token id

token_id =[]

for token in tokens:
    token_id.append(vocabulary[token])

print(token_id)

#using libraries

from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained(
    "gpt2"
)

text = "I love Generative AI"

tokens = tokenizer.tokenize(text)
print(tokens)

# to get token id 

token_id = tokenizer.encode(text)
print(token_id)

# to get text from token_id

decoded_text = tokenizer.decode(token_id)

print(decoded_text)



