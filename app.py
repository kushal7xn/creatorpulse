import os
import streamlit as st
from pymongo import MongoClient
import certifi
from google import genai
from dotenv import load_dotenv

# Load local environment variables if running locally
load_dotenv()

# Configure page layout
st.set_page_config(page_title="CreatorPulse - AI Inbox Manager", page_icon="⚡", layout="wide")

# Initialize Gemini and MongoDB clients
api_key = os.getenv("GEMINI_API_KEY")
mongo_uri = os.getenv("MONGODB_URI")

client = genai.Client(api_key=api_key)
db_client = MongoClient(mongo_uri, tlsCAFile=certifi.where())
db = db_client.creator_inbox_db
messages_collection = db.messages

st.title("⚡ CreatorPulse: AI Agentic Inbox")
st.markdown("Manage incoming creator DMs, automatically filter high-value brand deals, and draft AI replies.")

# Sidebar for sending new messages
with st.sidebar:
    st.header("Simulate Incoming DM")
    sender_name = st.text_input("Sender Name", value="Nike PR Team")
    message_content = st.text_area("Message Content", value="Hi! We love your reels. We want to sponsor your next video.")
    
    if st.button("Process Message"):
        if sender_name and message_content:
            with st.spinner("AI Agent is analyzing intent..."):
                prompt = f"""
                You are an AI assistant managing an Instagram creator's inbox.
                Analyze this DM from '{sender_name}': "{message_content}"
                
                1. Categorize the intent into exactly one of: [Brand Collab, Fan Love, Hate/Spam, General Question].
                2. Draft a short, professional, and engaging reply from the creator. If it's Hate/Spam, draft "IGNORE".
                
                Format your response exactly like this:
                Category: <category>
                Reply: <reply>
                """
                
                try:
                    response = client.models.generate_content(
                        model='gemini-3.5-flash-lite',
                        contents=prompt
                    )
                    text = response.text
                    
                    category_line, reply_line = text.strip().split('\n', 1)
                    intent = category_line.replace('Category:', '').strip()
                    reply = reply_line.replace('Reply:', '').strip()
                except Exception:
                    intent = "Unknown"
                    reply = "Could not generate reply."
                
                # Save to MongoDB
                doc = {
                    "sender": sender_name,
                    "content": message_content,
                    "intent_category": intent,
                    "ai_draft_reply": reply
                }
                messages_collection.insert_one(doc)
                st.success("Message processed and saved!")
                st.rerun()
        else:
            st.error("Please fill in both fields.")

# Main Dashboard: View Inbox
st.subheader("📥 Live Creator Inbox Database")

# Fetch all messages from MongoDB
all_messages = list(messages_collection.find().sort("_id", -1))

if not all_messages:
    st.info("No messages in the inbox yet. Use the sidebar to simulate an incoming DM!")
else:
    for msg in all_messages:
        intent = msg.get("intent_category", "General")
        
        # Color code badges based on intent
        badge_color = "gray"
        if "Brand" in intent:
            badge_color = "green"
        elif "Fan" in intent:
            badge_color = "blue"
        elif "Spam" in intent or "Hate" in intent:
            badge_color = "red"
            
        with st.container(border=True):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**From:** `{msg.get('sender')}`")
                st.markdown(f"**Message:** {msg.get('content')}")
            with col2:
                st.markdown(f"**Intent:** :{badge_color}[**{intent}**]")
                
            st.markdown(f"💬 **AI Drafted Reply:** *{msg.get('ai_draft_reply')}*")