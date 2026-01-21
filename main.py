from typing import Optional, List
from fastapi import FastAPI
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
import os
import re

# --- Config ---
MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb+srv://ezzaldinessamstayed_db_user:<db_password>@cluster0.txokmzq.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
)
if not MONGO_URI:
    raise RuntimeError("Set the MONGO_URI environment variable")

app = FastAPI()


# --- Startup / Shutdown lifecycle for DB client ---
@app.on_event("startup")
async def startup_db_client():
    app.state.mongo_client = AsyncIOMotorClient(MONGO_URI)
    app.state.db = app.state.mongo_client.studentsDB
    app.state.collection = app.state.db.messages


@app.on_event("shutdown")
async def shutdown_db_client():
    client = getattr(app.state, "mongo_client", None)
    if client:
        client.close()


# --- Pydantic models (simple, no Field(...) calls) ---
class MessageIn(BaseModel):
    message: str
    subject: Optional[str] = None
    class_name: Optional[str] = None
    name: Optional[str] = None
    age: Optional[int] = None


class MessageOut(MessageIn):
    id: str
    sentiment: str


# --- Utilities ---
def analyze_sentiment(message: str) -> str:
    # use word boundaries so "goodbye" doesn't match "good"
    message = message.lower()
    if re.search(r"\b(good|amazing|fun|great|excellent|awesome)\b", message):
        return "positive"
    return "negative"


# --- Routes ---
@app.get("/")
async def root():
    return {"message": "Welcome to the FastAPI REST API!"}

# -- add message ---
@app.post("/messages", response_model=MessageOut)
async def add_message(payload: MessageIn):
    collection = app.state.collection
    sentiment = analyze_sentiment(payload.message)

    doc = payload.model_dump()  # pydantic v2; if pydantic v1 use payload.dict()
    doc["sentiment"] = sentiment

    res = await collection.insert_one(doc)
    return MessageOut(id=str(res.inserted_id), **payload.model_dump(), sentiment=sentiment)

# -- get messages--
@app.get("/messages", response_model=List[MessageOut])
async def get_messages(limit: int = 10, offset: int = 0):
    collection = app.state.collection
    docs = await collection.find().skip(offset).limit(limit).to_list(length=limit)
    results = []
    for d in docs:
        # convert _id to id string and keep other fields
        d_id = str(d.get("_id"))
        d.pop("_id", None)
        results.append(MessageOut(id=d_id, **d))
    return results


@app.get("/search", response_model=List[MessageOut])
async def search_messages(query: str):
    collection = app.state.collection
    docs = await collection.find({"message": {"$regex": query, "$options": "i"}}).to_list(length=100)
    results = []
    for d in docs:
        d_id = str(d.get("_id"))
        d.pop("_id", None)
        results.append(MessageOut(id=d_id, **d))
    return results


@app.delete("/messages")
async def clear_messages():
    collection = app.state.collection
    await collection.delete_many({})
    return {"status": "all messages deleted"}


@app.get("/analyze")
async def analyze(group_by: Optional[str] = None):
    collection = app.state.collection

    if group_by in ("class", "subject"):
        field = "class_name" if group_by == "class" else "subject"
        pipeline = [
            {"$group": {"_id": f"${field}", "sentiments": {"$push": "$sentiment"}}}
        ]
    else:
        pipeline = [
            {"$group": {"_id": "all", "sentiments": {"$push": "$sentiment"}}}
        ]

    result = []
    async for doc in collection.aggregate(pipeline):
        sentiments = doc.get("sentiments", [])
        mode_sentiment = max(set(sentiments), key=sentiments.count) if sentiments else None

        result.append({
            "group": doc["_id"],
            "mode_sentiment": mode_sentiment
        })

    return result

