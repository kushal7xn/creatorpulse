import os
import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from google import genai  # Using the new official SDK
import certifi

# 1. Load environment variables from the .env file
load_dotenv()

# 2. Configure the Gemini API Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 3. Connect to MongoDB

# 3. Connect to MongoDB
db_client = AsyncIOMotorClient(
    os.getenv("MONGODB_URI"), 
    tlsCAFile=certifi.where()
)
db = db_client.creator_inbox_db
messages_collection = db.messages

# 4. Define the GraphQL Data Types
@strawberry.type
class Message:
    id: str
    sender: str
    content: str
    intent_category: str
    ai_draft_reply: str

# 5. Define Queries (Reading Data)
@strawberry.type
class Query:
    @strawberry.field
    async def get_messages(self) -> list[Message]:
        messages = []
        cursor = messages_collection.find({})
        async for doc in cursor:
            messages.append(Message(
                id=str(doc["_id"]),
                sender=doc["sender"],
                content=doc["content"],
                intent_category=doc["intent_category"],
                ai_draft_reply=doc["ai_draft_reply"]
            ))
        return messages

# 6. Define Mutations (Writing Data & Triggering AI)
@strawberry.type
class Mutation:
    @strawberry.mutation
    async def process_dm(self, sender: str, content: str) -> Message:
        prompt = f"""
        You are an AI assistant managing an Instagram creator's inbox.
        Analyze this DM from '{sender}': "{content}"
        
        1. Categorize the intent into exactly one of: [Brand Collab, Fan Love, Hate/Spam, General Question].
        2. Draft a short, professional, and engaging reply from the creator. If it's Hate/Spam, draft "IGNORE".
        
        Format your response exactly like this:
        Category: <category>
        Reply: <reply>
        """
        
        # Call Gemini using the new asynchronous SDK pattern
        response = await client.aio.models.generate_content(
            model='gemini-3.5-flash-lite',
            contents=prompt
        )
        text = response.text
        
        # Parse Gemini's output
        try:
            category_line, reply_line = text.strip().split('\n', 1)
            intent = category_line.replace('Category:', '').strip()
            reply = reply_line.replace('Reply:', '').strip()
        except Exception:
            intent = "Unknown"
            reply = "Could not generate reply."
            
        # Save the structured data to MongoDB
        doc = {
            "sender": sender,
            "content": content,
            "intent_category": intent,
            "ai_draft_reply": reply
        }
        result = await messages_collection.insert_one(doc)
        
        return Message(
            id=str(result.inserted_id),
            sender=sender,
            content=content,
            intent_category=intent,
            ai_draft_reply=reply
        )

# 7. Initialize the Application
schema = strawberry.Schema(query=Query, mutation=Mutation)
graphql_app = GraphQLRouter(schema)

app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")