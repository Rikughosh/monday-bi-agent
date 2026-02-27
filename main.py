from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os
from dotenv import load_dotenv
import json

from monday_client import fetch_board
from bi_logic import analyze_pipeline
from tools import tools

load_dotenv()

app = FastAPI()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

DEALS_BOARD_ID = 1234567890   # <-- REPLACE WITH YOUR REAL ID

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {"role": "system", "content": "You are a founder-level BI agent. Always fetch live board data before answering."},
            {"role": "user", "content": req.message}
        ],
        tools=tools
    )

    message = response.choices[0].message

    if message.tool_calls:
        tool_call = message.tool_calls[0]
        args = json.loads(tool_call.function.arguments)

        live_data = fetch_board(args["board_id"])

        items = live_data["data"]["boards"][0]["items_page"]["items"]

        total, missing = analyze_pipeline(items)

        return {
            "insight": f"Total pipeline value is ${total:,.2f}",
            "data_quality_note": f"{missing} records had missing revenue (treated as 0).",
            "tool_trace": {
                "tool_called": tool_call.function.name,
                "arguments": args,
                "records_retrieved": len(items)
            }
        }

    return {"response": message.content}