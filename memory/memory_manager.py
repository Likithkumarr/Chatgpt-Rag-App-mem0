import os
from mem0 import MemoryClient
from dotenv import load_dotenv

load_dotenv()

memory_client = MemoryClient(
    api_key=os.getenv("MEM0_API_KEY")
)

class MemoryManager:
    """
    Central Mem0 interface for the PDF chatbot.
    """

    @staticmethod
    def read(user_id: str, query: str, limit: int = 5):
        """Fetch relevant long-term memories."""
        try:
            memories = memory_client.search(
                query=query,
                filters={"user_id": user_id},
                limit=limit
            )

            #  DEBUG PRINT (you WILL see this once chat is used)
            print("[MEM0 READ]", memories)

            return memories or []

        except Exception as e:
            print("[MEM0 READ ERROR]", e)
            return []

    @staticmethod
    def write(user_id: str, content: str, tags=None):
        """Store meaningful insights/preferences."""
        #  Check number of words, not characters
        if not content or len(content.strip().split()) < 20:
            return

        try:
            memory_client.add(
                user_id=user_id,
                messages=[
                    {
                        "role": "assistant",
                        "content": content.strip()
                    }
                ],
                tags=tags or []
            )

            #  DEBUG PRINT
            print("[MEM0 WRITE] Memory stored")

        except Exception as e:
            print("[MEM0 WRITE ERROR]", e)






# import os
# from mem0 import MemoryClient
# from dotenv import load_dotenv

# load_dotenv()

# memory_client = MemoryClient(
#     api_key=os.getenv("MEM0_API_KEY")
# )

# class MemoryManager:
#     """
#     Central Mem0 interface for the app.
#     """

#     @staticmethod
#     def read(user_id: str, query: str, limit: int = 5):
#         """Fetch relevant memories."""
#         try:
#             return memory_client.search(
#                 query=query,
#                 user_id=user_id,
#                 limit=limit
#             ) or []
#         except Exception:
#             return []

#     @staticmethod
#     def write(user_id: str, content: str, tags=None):
#         """Store meaningful insights/preferences."""
#         if not content or len(content.strip()) < 20:
#             return  # avoid junk memory
#         try:
#             memory_client.add(
#                 content=content.strip(),
#                 user_id=user_id,
#                 tags=tags or []
#             )
#         except Exception:
#             pass