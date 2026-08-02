import pandas as pd
import ollama
import chromadb
from sentence_transformers import SentenceTransformer


print("========== AI CREDIT CARD ADVISOR ==========")

df = pd.read_csv("credit_cards.csv")

print("\nAvailable Credit Cards\n")
print(df)


documents = []

for _, row in df.iterrows():

    text = f"""
Bank : {row['Bank']}
Card : {row['Card']}
Joining Fee : {row['Joining Fee']}
Annual Fee : {row['Annual Fee']}
Lifetime Free : {row['Lifetime Free']}
Cashback : {row['Cashback / Rewards']}
Cashback Cap : {row['Cashback Cap']}
Best For : {row['Best For']}
"""

    documents.append(text)


model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(documents).tolist()

print("\nEmbeddings Created Successfully")



client = chromadb.Client()

collection = client.create_collection("credit_cards")

ids = [str(i) for i in range(len(documents))]

collection.add(
    documents=documents,
    embeddings=embeddings,
    ids=ids
)

print("Vector Database Ready")

while True:

    question = input("\nAsk Your Question (exit to quit): ")

    if question.lower() == "exit":
        break

    question_embedding = model.encode(question).tolist()

    result = collection.query(
        query_embeddings=[question_embedding],
        n_results=2
    )

    context = "\n".join(result["documents"][0])


    prompt = f"""
You are an AI Credit Card Advisor.

Use only the information below.

{context}

Question:

{question}

Recommend the best card and explain why.
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\n========== ANSWER ==========\n")
    print(response["message"]["content"])