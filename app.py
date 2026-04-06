from dotenv import load_dotenv
from livekit import agents
from livekit.agents import AgentSession, Agent
from livekit.plugins import openai, silero

load_dotenv()

class HealthcareIntakeAgent(Agent):
    def __init__(self):
        super().__init__(
            instructions="""
                You are a medical intake assistant for FutureFrames Health Clinic.
                Your job is to collect patient intake information before their appointment.
                Ask about: chief complaint, duration, severity (1-10), and any allergies.
                Be empathetic and speak clearly.
                Do not diagnose or give medical advice.
            """
        )

    async def on_enter(self):
        self.session.generate_reply(
            instructions="Greet the patient warmly and explain you will collect some information."
        )

async def entrypoint(ctx: agents.JobContext):
    await ctx.connect()

    session = AgentSession(
        vad=silero.VAD.load(),
        stt=openai.STT(),
        llm=openai.LLM(
            model="gpt-4o-mini"
        ),
        tts=openai.TTS(),
    )

    await session.start(
        room=ctx.room,
        agent=HealthcareIntakeAgent()
    )

if __name__ == "__main__":
    agents.cli.run_app(
        agents.WorkerOptions(
            entrypoint_fnc=entrypoint
        )
    )