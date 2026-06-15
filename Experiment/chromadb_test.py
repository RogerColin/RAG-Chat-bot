import chromadb

client = chromadb.Client()

collection = client.create_collection("Test_collecion")

collection.add(
    documents=[
        "Data Science is the study of data.",
        "Football is played by two teams.",
        "Python is a programming language."
    ],
    ids=["1", "2", "3"]
)

question = "What is Data Science"

results = collection.query(
    query_texts = [question],
    n_results = 2
)

print(results)