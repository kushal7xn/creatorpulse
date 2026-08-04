# Agentic Creator Inbox Manager

## Overview
One of the biggest pain points for creators is inbox overload. High-paying brand collaboration requests frequently get lost underneath spam and general fan mail. 

This project is an AI-agentic backend built for the creator economy. It exposes a **GraphQL API** that intercepts incoming messages, stores them in **MongoDB**, and utilizes **Google's Gemini LLM** to instantly classify the intent of the message (Brand Collab, Fan Love, Spam) and auto-draft a contextual reply.

## Tech Stack
* **Language:** Python
* **API Framework:** FastAPI, Strawberry (GraphQL)
* **Database:** MongoDB Atlas (AsyncIOMotorClient)
* **AI Integration:** Google GenAI SDK (Gemini 3.5 Flash Lite)

## Features
* **GraphQL Mutations:** Accepts incoming DMs and routes them through the LLM for intent classification before database insertion.
* **Agentic Routing:** Automatically isolates "Brand Collab" requests from noise and drafts professional responses.
* **Asynchronous Architecture:** Built using `motor` and `asyncio` to handle high-throughput concurrent requests without blocking.

## How to Run Locally
1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Create a `.env` file and add your `GEMINI_API_KEY` and `MONGODB_URI`.
5. Run the server: `uvicorn main:app --reload`
6. Navigate to `http://localhost:8000/graphql` to test queries and mutations.
