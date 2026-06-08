import chromadb

client = chromadb.Client()

collection = client.create_collection("Test_collecion")

print("Collection created")