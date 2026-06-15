from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim
model = SentenceTransformer("all-MiniLM-L6-v2")


text1 = "Data Science is the study of data."
text2 = "Data analytics involves analyzing data"
text3 = "Football is played by 2 teams"


embedding1 = model.encode(text1)
embedding2 = model.encode(text2)
embedding3 = model.encode(text3)

print("Data Science vs Data Analytics")
similarity1 = cos_sim(embedding1,embedding2)
print(similarity1)

print()

print("Data Science vs Football")
similarity2 = cos_sim(embedding1,embedding3)
print(similarity2)

