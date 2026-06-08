import os
from dotenv import load_dotenv
from mem0 import MemoryClient

load_dotenv()

client = MemoryClient(api_key=os.getenv("MEM0_API_KEY"))

# WRITE memory
client.add(
    user_id="test_user",
    messages=[
        {
            "role": "assistant",
            "content": "User frequently conducts attrition analyses and prefers to visualize the results using line charts."
        }
    ],
    tags=["test"]
)

#  READ memory
results = client.search(
    query="attrition",
    filters={"user_id": "test_user"},
    limit=3
)

print("Mem0 Search Results:")

for item in results["results"]:
    print("-", item["memory"])
