# VoiceCare — AI Medical Intake Assistant
### Built with LiveKit Agents · OpenAI · Python

> A real-time voice AI agent that conducts medical intake conversations with patients — collecting chief complaint, duration, severity, and allergies — before their appointment.

---

## Demo

> 📹 [Watch the demo video](#) — replace this link with your recorded video

**Sample conversation:**

```
Agent:   Hello! Welcome to FutureFrames Health Clinic. I'm your intake 
         assistant today. Could you tell me what brings you in?

Patient: I have a headache for 3 days.

Agent:   I'm sorry to hear that. On a scale of 1 to 10, how would you 
         rate the severity?

Patient: About a 7. I'm also allergic to penicillin.

Agent:   Thank you for sharing that. A severity of 7 with a known 
         penicillin allergy has been noted. Is there anything else 
         you'd like to share before your appointment?
```

---

## Architecture

```
Patient (browser mic)
        │
        ▼
LiveKit Cloud  ──────────────────────────────────────┐
(wss://demo.livekit.cloud)                           │
        │                                            │
        ▼                                            │
  AI Agent (app.py)                                  │
  running on local / VPS                             │
        │                                            │
        ├── OpenAI Whisper  (Speech → Text)          │
        ├── GPT-4o mini     (Text → Response)        │
        └── OpenAI TTS      (Response → Audio)       │
                                                     │
        ▼                                            │
LiveKit routes audio back to patient ◄───────────────┘
```

All routing happens through LiveKit Cloud. Only OpenAI API calls go to the internet. Sub-1-second response times achieved in testing (`llm_ttft: ~880ms`).

---

## Tech Stack

| Component | Technology |
|---|---|
| Real-time voice routing | LiveKit Cloud |
| Agent framework | livekit-agents 1.5.x |
| Speech to Text | OpenAI Whisper |
| Language Model | GPT-4o mini |
| Text to Speech | OpenAI TTS |
| Voice Activity Detection | Silero VAD |
| Language | Python 3.11 |

---

## Project Structure

```
livekit/
├── app.py          # Main agent — all AI logic lives here
├── .env            # API credentials (not committed)
├── .gitignore      # Excludes .env and venv
├── venv/           # Python virtual environment
└── README.md       # This file
```

---

## What the Agent Does

The `HealthcareIntakeAgent` class defines the AI's persona and behaviour:

- Introduces itself as a medical intake assistant
- Collects 4 structured intake fields:
  - Chief complaint (what brings the patient in)
  - Duration (how long they have had the issue)
  - Severity on a scale of 1 to 10
  - Known allergies
- Maintains an empathetic, calm tone throughout
- Strictly does not diagnose or give medical advice (guardrail enforced in system prompt)
- Greets the patient proactively on connection via `on_enter`

---

## Setup and Installation

### Prerequisites

- Python 3.10 or higher
- Docker Desktop (for local LiveKit server, optional)
- LiveKit Cloud account (free tier — no credit card required)
- OpenAI API key with billing configured

### Step 1 — Clone the repo

```bash
git clone https://github.com/joyvishtech-del/voicecare-intake-agent.git
cd voicecare-intake-agent
```

### Step 2 — Create and activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install "livekit-agents[openai,silero,turn-detector]~=1.4" python-dotenv
```

### Step 4 — Create your .env file

```bash
OPENAI_API_KEY=your_openai_api_key_here

LIVEKIT_URL=wss://your-project.livekit.cloud
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
```

Get your LiveKit credentials from [cloud.livekit.io](https://cloud.livekit.io) → Settings → API Keys.

### Step 5 — Run the agent

```bash
# Console mode (type to test, no mic needed)
python app.py console

# Dev mode (connect via LiveKit Playground with real voice)
python app.py dev
```

### Step 6 — Test with real voice

1. Run the agent with `python app.py dev`
2. Open [agents-playground.livekit.io](https://agents-playground.livekit.io)
3. Click LiveKit Cloud → select your project → Connect
4. Allow microphone access
5. Speak as a patient

---

## Key Learning — How the Pipeline Works

```
You speak
    │
    ▼
Silero VAD detects speech start/end
    │
    ▼
OpenAI Whisper converts audio → text
    │
    ▼
GPT-4o mini reads system prompt + your text → generates response
    │
    ▼
OpenAI TTS converts response text → audio
    │
    ▼
LiveKit routes audio back to your browser
    │
    ▼
You hear the agent speak
```

Total round-trip latency achieved: **under 1 second**.

---

## System Prompt Design

The agent's behaviour is entirely controlled by the system prompt in `app.py`:

```python
instructions="""
    You are a medical intake assistant for FutureFrames Health Clinic.
    Your job is to collect patient intake information before their appointment.
    Ask about: chief complaint, duration, severity (1-10), and any allergies.
    Be empathetic and speak clearly.
    Do not diagnose or give medical advice.
"""
```

This single prompt defines:
- The AI's role and organisation
- The structured data to collect
- The tone and communication style
- The safety guardrail (no diagnosis)

---

## Production Roadmap

- [ ] Deploy agent to Hostinger VPS for 24/7 availability
- [ ] Connect intake summary output to n8n workflow
- [ ] Route structured intake data to VitalView Labs doctor review pipeline
- [ ] Add escalation trigger for critical symptoms (severity 8+, chest pain, breathing difficulty)
- [ ] Add patient identification at conversation start
- [ ] Disable LiveKit observability for real patient data (HIPAA consideration)

---

## Author

**Viswaath **
Founder, FutureFrames AI — "The Future, Frame by Frame"

- GitHub: [@joyvishtech-del](https://github.com/joyvishtech-del)
- YouTube: [@FutureFramesAI-V](https://youtube.com/@FutureFramesAI-V)
- Built as part of the FutureFrames AI healthcare AI education series

---

## License

MIT License — feel free to fork, adapt, and build on this for your own healthcare AI projects.
