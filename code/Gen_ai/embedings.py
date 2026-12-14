import numpy as np

from sklearn.metrics.pairwise import cosine_similarity


# vector_a = np.array([1,2,3])
# vector_b = np.array([3,4,5])

# similarity = cosine_similarity(
#     [vector_a],[vector_b]
# )

# print(similarity)

# #create own similarity function


# def cosine_similarity(a,b):

#     dot_product = np.dot(a,b)

#     magnitude_a = np.linalg.norm(a)
#     magnitude_b = np.linalg.norm(b)

#     similarity = dot_product/(magnitude_a*magnitude_b)


#     return similarity


# a = np.array([1,2,3])
# b = np.array([3,4,5])

# print(cosine_similarity(a,b))

#uding embedding model

from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

sentences = [
    "I want to buy a car",
    "I want to purchase an automobile",
    "I love eating pizza"
]

embeddings = model.encode(sentences)

print(embeddings)


query = "I need to purchase a vehicle"

query_embeddings = model.encode([query])

scores = cosine_similarity(
    query_embeddings,embeddings
)[0]

best_match = scores.argmax()

print(sentences[best_match])
print(scores[best_match])