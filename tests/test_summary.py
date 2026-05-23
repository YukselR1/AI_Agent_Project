import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from agents.nlp.speech_to_text_agent import SpeechToTextAgent
from agents.nlp.summary_agent import SummaryAgent


state = {
    "audio_path": "data/cleaned_test_toplanti.wav",
    "transcript": "",
    "summary": ""
}


stt_agent = SpeechToTextAgent()

summary_agent = SummaryAgent()


state = stt_agent.run(state)

state = summary_agent.run(state)

print("\nTRANSCRIPT:\n")
print(state["transcript"])

print("\nSUMMARY:\n")
print(state["summary"])