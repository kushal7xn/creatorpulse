# ⚡ CreatorPulse: AI Agentic Creator Inbox Manager

## Overview
One of the biggest pain points for creators is inbox overload. High-paying brand collaboration requests frequently get lost underneath spam and general fan mail[cite: 1]. 

This project is an AI-agentic application built for the creator economy[cite: 1]. It features an interactive **Streamlit UI** and a backend pipeline that intercepts incoming messages, stores them in **MongoDB Atlas**, and utilizes **Google's Gemini LLM** to instantly classify the intent of the message (Brand Collab, Fan Love, Spam, General) and auto-draft a contextual reply.

## 🚀 Live Demo
* **Web UI Dashboard:** [https://creator-inbox-agent.onrender.com](https://creator-inbox-agent.onrender.com) *(Note: Please allow 30 seconds for the free instance to spin up)*

## Tech Stack
* **Language:** Python
* **Frontend UI:** Streamlit
* **API / Backend:** FastAPI, Strawberry (GraphQL)
* **Database:** MongoDB Atlas (PyMongoClient / Motor)
* **AI Integration:** Google GenAI SDK (Gemini 3.5 Flash Lite)
* **Hosting:** Render

## Features
* **Interactive Web Dashboard:** A clean, user-friendly UI where creators can simulate incoming DMs and view organized inbox feeds in real-time.
* **Agentic Intent Classification:** Automatically isolates high-value "Brand Collab" requests from spam and generates professional responses.
* **Persistent Cloud Database:** Logs all messages, sender details, categories, and AI drafts securely into MongoDB Atlas.

## How to Run Locally

1. Clone the repository.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
