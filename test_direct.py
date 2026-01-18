"""
Direct Room Test - Join a specific LiveKit room and test the agent
This bypasses agent worker dispatch and directly connects to a room
"""

import asyncio
import logging
import os
import json
import time
from dotenv import load_dotenv

load_dotenv()

from livekit import rtc
from livekit.agents import llm
from livekit.plugins import google

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load mock database
MOCK_DB_PATH = os.path.join(os.path.dirname(__file__), "mock_database.json")
with open(MOCK_DB_PATH, "r") as f:
    MOCK_DB = json.load(f)

# Tool functions
def get_customer_info(customer_id: str) -> str:
    """Retrieve customer information from the database"""
    logger.info(f"Tool called: get_customer_info({customer_id})")
    customer = MOCK_DB["customers"].get(customer_id)
    if customer:
        return json.dumps({"success": True, "customer": customer})
    else:
        return json.dumps({"success": False, "error": f"Customer {customer_id} not found"})


def check_order_status(order_id: str) -> str:
    """Check order status"""
    logger.info(f"Tool called: check_order_status({order_id})")
    order = MOCK_DB["orders"].get(order_id)
    if order:
        return json.dumps({"success": True, "order": order})
    else:
        return json.dumps({"success": False, "error": f"Order {order_id} not found"})


def create_support_ticket(reason: str, urgency: str = "medium") -> str:
    """Create escalation ticket"""
    ticket_id = f"TICKET-{int(time.time())}"
    logger.warning(f"🚨 ESCALATION: {ticket_id} - {reason}")
    return json.dumps({
        "success": True,
        "ticket_id": ticket_id,
        "message": f"A human agent will contact you shortly. Ticket: {ticket_id}"
    })


async def main():
    """Direct room connection for testing"""
    
    # Room name - IMPORTANT: You must join this SAME room name in the playground!
    ROOM_NAME = "test-call-center"
    
    logger.info(f"🎯 Connecting to room: {ROOM_NAME}")
    logger.info(f"📝 Join this room in the playground: https://agents-playground.livekit.io/")
    logger.info(f"   Room name to enter: {ROOM_NAME}")
    
    # Create LiveKit room
    room = rtc.Room()
    
    # Room event handlers
    @room.on("participant_connected")
    def on_participant_connected(participant: rtc.RemoteParticipant):
        logger.info(f"✅ Participant joined: {participant.identity}")
    
    # Connect to the room
    url = os.getenv("LIVEKIT_URL")
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    
    # Generate token for the agent
    from livekit import api
    token = api.AccessToken(api_key, api_secret) \
        .with_identity("ai-agent") \
        .with_name("AcmeCorp Agent") \
        .with_grants(api.VideoGrants(
            room_join=True,
            room=ROOM_NAME,
        )).to_jwt()
    
    await room.connect(url, token)
    logger.info(f"✅ Connected to room!")
    
    # Initialize Gemini model
    gemini_model = google.realtime.RealtimeModel(
        model="gemini-2.0-flash-exp",
        voice="Puck",
        temperature=0.8,
        instructions="""You are an empathetic customer support agent for AcmeCorp.
         Use the available tools to help customers with orders and account information.
         If you cannot help or they ask for a human, create a support ticket.""",
    )
    
    # Create assistant
    assistant = google.realtime.RealtimeAssistant(
        model=gemini_model,
        tools=[get_customer_info, check_order_status, create_support_ticket],
    )
    
    # Start assistant in this room
    assistant.start(room)
    await asyncio.sleep(1)
    
    # Send greeting
    logger.info("💬 Sending greeting...")
    if assistant.sessions:
        session = assistant.sessions[0]
        session.conversation.item.create(
            llm.ChatMessage(
                role="assistant",
                content="Hello! Thank you for calling AcmeCorp. I'm your AI assistant. How can I help you today?",
            )
        )
        session.response.create()
    
    logger.info("✅ Agent is live! Waiting for calls...")
    logger.info("=" * 60)
    logger.info("🎤 TO TEST: Go to https://agents-playground.livekit.io/")
    logger.info(f"    1. Click 'Manual' tab")
    logger.info(f"    2. Enter Room: {ROOM_NAME}")
    logger.info(f"    3. Enter your LiveKit URL and token")
    logger.info("=" * 60)
    
    # Keep running
    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        logger.info("👋 Shutting down...")
        await room.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
