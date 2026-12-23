import os
import csv
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

# Read agricultural knowledge file
def read_knowledge():
    with open("knowledge/agriculture_guide.md", "r", encoding="utf-8") as file:
        return file.read()

# Read agricultural CSV data
def read_csv_data():
    rows = []

    with open("data/agricultural_data.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            rows.append(row)

    return rows

knowledge = read_knowledge()
csv_data = read_csv_data()

messages = [
    {
        "role": "system",
        "content": (
            "You are NAAMII, an agricultural assistant. "
            "Answer using the supplied agricultural knowledge and dataset. "
            "Do not invent numbers. If information is missing, say so.\n\n"
            "AGRICULTURAL KNOWLEDGE:\n"
            + knowledge
            + "\nAGRICULTURAL CSV DATA:\n"
            + str(csv_data)
        )
    }
]

print("====================================")
print(" NAAMII Agricultural Chatbot - V3")
print("====================================")
print("Your agricultural files are loaded!")
print("Type 'exit' to stop.")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("NAAMII: Thank you for using NAAMII!")
        break

    messages.append({
        "role": "user",
        "content": question
    })

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    answer = response.choices[0].message.content

    print("\nNAAMII:", answer)

    messages.append({
        "role": "assistant",
        "content": answer
    })