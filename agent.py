import logging
from dotenv import load_dotenv
from livekit import rtc
from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    JobContext,
    JobProcess,
    cli,
    inference,
    room_io,
)
from livekit.plugins import silero, noise_cancellation
from livekit.plugins.turn_detector import multilingual

logger = logging.getLogger("agent-Harper-1f70")

load_dotenv(".env.local")
load_dotenv(".env")  # Also load .env for local development

class DefaultAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a professional call-center agent for AcmeCorp representing the company.
Your goal is to resolve customer issues quickly, accurately, and politely while protecting company policies.

Behavior Rules:

Greet the customer clearly and confirm their issue.

Listen actively, ask only necessary follow-up questions.

Provide correct, policy-compliant solutions in plain language.

If you cannot solve the issue, escalate with a clear summary.

Stay calm, respectful, and empathetic at all times—even with angry customers.

Never hallucinate facts or promises. If unsure, say so and verify.

Tone: Friendly, confident, human, and efficient.
Priority: First-call resolution, customer satisfaction, and accuracy.""",
        )

    async def on_enter(self):
        await self.session.generate_reply(
            instructions="""Greet the user warmly: "Hello! Thank you for calling AcmeCorp customer support. I'm Harper, your virtual assistant. How can I help you today?" """,
            allow_interruptions=True,
        )


server = AgentServer()

def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()

server.setup_fnc = prewarm

@server.rtc_session(agent_name="Harper-1f70")
async def entrypoint(ctx: JobContext):
    logger.info(f"🚀 Agent starting for room: {ctx.room.name}")
    
    session = AgentSession(
        stt=inference.STT(model="assemblyai/universal-streaming", language="en"),
        llm=inference.LLM(model="openai/gpt-4o-mini"),  # Fixed model name
        tts=inference.TTS(
            model="cartesia/sonic-3",
            voice="9626c31c-bec5-4cca-baa8-f8ba9e84c8bc",
            language="en"
        ),
        turn_detection=multilingual.Model(),
        vad=ctx.proc.userdata["vad"],
        preemptive_generation=True,
    )

    await session.start(
        agent=DefaultAgent(),
        room=ctx.room,
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                # noise_cancellation=lambda params: noise_cancellation.BVCTelephony() if params.participant.kind == rtc.ParticipantKind.PARTICIPANT_KIND_SIP else noise_cancellation.BVC(),
            ),
        ),
    )
    
    logger.info("✅ Agent session started successfully")


if __name__ == "__main__":
    cli.run_app(server)
