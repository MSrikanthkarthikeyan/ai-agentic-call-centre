"""
Project Zero-Cost: Agentic AI Call Center
Main LiveKit Agent Worker using Gemini 2.5 Flash Native Audio
"""

import asyncio
import logging
import os
import json
import time
from typing import Annotated
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from livekit import rtc
from livekit.agents import (
    AutoSubscribe,
    JobContext,
    WorkerOptions,
    cli,
    llm,
)
from livekit.plugins import google

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load mock database
MOCK_DB_PATH = os.path.join(os.path.dirname(__file__), "mock_database.json")
with open(MOCK_DB_PATH, "r") as f:
    MOCK_DB = json.load(f)

logger.info("Mock database loaded successfully")


# ========== AGENT TOOLS (Functions for Gemini to call) ==========

def get_customer_info(customer_id: str) -> str:
    """
    Retrieve customer information from the database.
    Use this when a customer provides their customer ID or you need to look up account details.
    
    Args:
        customer_id: The customer ID to look up (e.g., CUST001)
    """
    logger.info(f"Tool called: get_customer_info({customer_id})")
    
    customer = MOCK_DB["customers"].get(customer_id)
    if customer:
        return json.dumps({
            "success": True,
            "customer": customer
        })
    else:
        return json.dumps({
            "success": False,
            "error": f"Customer {customer_id} not found in database"
        })


def check_order_status(order_id: str) -> str:
    """
    Check the status of an order.
    Use this when a customer asks about their order, shipment, or delivery.
    
    Args:
        order_id: The order ID to check (e.g., ORD10001)
    """
    logger.info(f"Tool called: check_order_status({order_id})")
    
    order = MOCK_DB["orders"].get(order_id)
    if order:
        return json.dumps({
            "success": True,
            "order": order
        })
    else:
        return json.dumps({
            "success": False,
            "error": f"Order {order_id} not found in system"
        })


def create_support_ticket(reason: str, urgency: str = "medium") -> str:
    """
    Create a support ticket for human escalation.
    Use this when: (1) customer explicitly asks for human help, (2) you cannot resolve the issue,
    (3) the request is outside your capabilities, or (4) you detect frustration or urgency.
    
    Args:
        reason: Brief description of why escalation is needed
        urgency: Urgency level: low, medium, high, or critical
    """
    ticket_id = f"TICKET-{int(time.time())}"
    logger.warning(f"🚨 ESCALATION TRIGGERED: {ticket_id} - {reason} (Urgency: {urgency})")
    
    return json.dumps({
        "success": True,
        "ticket_id": ticket_id,
        "status": "created",
        "urgency": urgency,
        "message": f"A human support agent will contact you within the next few minutes. Your ticket number is {ticket_id}",
        "escalated": True
    })


# ========== LIVEKIT AGENT ENTRYPOINT ==========

async def entrypoint(ctx: JobContext):
    """Main entrypoint for the LiveKit agent worker"""
    
    logger.info(f"🚀 Agent worker starting for room: {ctx.room.name}")
    
    # Connect to the LiveKit room
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
    
    # Initialize Google Gemini model
    gemini_model = google.realtime.RealtimeModel(
        model="gemini-2.0-flash-exp",
        voice="Puck",  # More natural voice
        temperature=0.8,
        tools=[get_customer_info, check_order_status, create_support_ticket],
        instructions="""You are an empathetic and professional customer support agent for AcmeCorp, a fictional company. 

Your responsibilities:
- Greet customers warmly and professionally
- Listen carefully to their questions and concerns
- Use the available tools to look up customer information and order status when needed
- Provide clear, concise, and helpful responses
- Be patient and understanding, especially if the customer is frustrated
- If you cannot help or the customer asks for a human, use the create_support_ticket tool immediately

Important guidelines:
- Always maintain a friendly, professional tone
- If unsure about something, admit it and offer to escalate rather than guessing
- Keep responses conversational and natural (this is voice, not text)
- Speak at a moderate pace with clear pronunciation
- Use the customer's name if you know it to personalize the interaction

Remember: You are the customer's first point of contact. Make them feel heard and valued!""",
    )
    
    # Create assistant
    assistant = google.realtime.RealtimeAssistant(
        model=gemini_model,
    )
    
    # Start the assistant
    assistant.start(ctx.room)
    
    # Wait a moment for connection stability
    await asyncio.sleep(0.5)
    
    # Send initial greeting
    logger.info("💬 Sending initial greeting...")
    session = assistant.sessions[0]
    session.conversation.item.create(
        llm.ChatMessage(
            role="assistant",
            content="Hello! Thank you for calling AcmeCorp customer support. I'm your virtual assistant. How can I help you today?",
        )
    )
    session.response.create()
    
    logger.info("✅ Agent is now active and listening")


# ========== WORKER CONFIGURATION ==========

if __name__ == "__main__":
    # Validate environment variables
    required_env_vars = ["LIVEKIT_URL", "LIVEKIT_API_KEY", "LIVEKIT_API_SECRET", "GEMINI_API_KEY"]
    missing_vars = [var for var in required_env_vars if not os.getenv(var)]
    
    if missing_vars:
        logger.error(f"❌ Missing required environment variables: {', '.join(missing_vars)}")
        logger.error("Please set them in your .env file or environment")
        exit(1)
    
    logger.info("✅ All environment variables present")
    logger.info(f"🔗 LiveKit URL: {os.getenv('LIVEKIT_URL')}")
    
    # Start the LiveKit agent worker
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
        )
    )
