import asyncio
import os
import requests
from dotenv import load_dotenv
from livekit import api, agents
from livekit.agents import (
    AgentSession,
    Agent,
    RoomInputOptions,
    RunContext,
    function_tool,
)
from livekit.plugins import openai

# -------------------------------------
# Load environment variables
# -------------------------------------
load_dotenv()

LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
LIVEKIT_URL = os.getenv("LIVEKIT_URL")


# -------------------------------------
# Tools for knowledge base
# -------------------------------------

@function_tool
async def create_query(context: RunContext, query: str, caller_id: str = "default"):
    url = "http://localhost:8000/create_query"
    payload = {"caller_id": caller_id, "question": query}
    headers = {"Content-Type": "application/json"}
    response = requests.post(url, json=payload, headers=headers)

    if response.status_code == 200:
        data = response.json()
        query_id = data.get("request_id")
        pending = data.get("pending")

        # ✅ If the AI doesn’t know, respond politely before escalating
        if pending:
            # This message will be spoken or displayed to the caller
            print("🤖 AI Agent: Let me check with my supervisor and get back to you.")
            return {
                "message": "Let me check with my supervisor and get back to you.",
                "query_id": query_id,
            }

        # ✅ If AI knows the answer
        resolution = data.get("response")
        return {"resolution": resolution}

    else:
        return {"error": "Failed to create query"}


@function_tool
async def check_query_resolution(context: RunContext, query_id: str, original_query: str):
    url = f"http://localhost:8000/check_query/{query_id}"
    headers = {"Content-Type": "application/json"}

    while True:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            status = data.get("status")

            if status == "RESOLVED":
                resolution = data.get("response")
                return {"resolution": resolution}
            else:
                await asyncio.sleep(5)
        elif response.status_code == 404:
            return {"error": "Query ID not found"}
        else:
            return {"error": "Failed to retrieve query resolution"}


# -------------------------------------
# LiveKit Agent Entrypoint
# -------------------------------------

async def entrypoint(ctx: agents.JobContext):
    await ctx.connect()

    agent = Agent(
        instructions=(
            "You are a friendly assistant for a local salon. "
            "Answer questions accurately if you know the answer. "
            "For unknown queries, use the available tools to create and resolve queries."
        ),
        tools=[create_query, check_query_resolution],
    )

    session = AgentSession(llm=openai.realtime.RealtimeModel(voice="coral"))
    await session.start(room=ctx.room, agent=agent, room_input_options=RoomInputOptions())


# -------------------------------------
# Create Room + Start Agent (Async Safe)
# -------------------------------------

# async def main():
#     client = api.LiveKitAPI(LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
#     room_name = "ai-agent-room"

#     try:
#         print(f"🔹 Creating room: {room_name}")
#         await asyncio.to_thread(
#             client.create_room,
#             name=room_name,
#             empty_timeout=300,
#             max_participants=10,
#         )
#         print(f"✅ Room created successfully: {room_name}")
#     except Exception as e:
#         print(f"Room may already exist or creation failed: {e}")
async def main():
    print(" Starting LiveKit agent worker...")
    await agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))


if __name__ == "__main__":
    import nest_asyncio
    nest_asyncio.apply()
    asyncio.get_event_loop().run_until_complete(main())
