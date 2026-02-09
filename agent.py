import json
from time import perf_counter

from langchain_ollama import ChatOllama

llm = ChatOllama(model="qwen3:4b")
file_path = r"D:\Projects\pytests\version1\practise\cache.json"
start = perf_counter()

# Load cache
try:
    with open(file_path, "r", encoding="utf-8") as file:
        files = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    files = []

query = input("Enter the question:\n").strip()

for entry in files:
    if entry["question"].strip().lower() == query.lower():
        print(entry["answer"])
        break
else:
    res = llm.invoke(query)
    print(res.content)

    files.append({"question": query, "answer": res.content})
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(files, file, indent=4, ensure_ascii=False)

end = perf_counter()
print("\n" + "__ " * 45)
print(f"Execution time: {end - start:.6f} seconds")
