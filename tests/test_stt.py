import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.nlp.speech_to_text_agent import SpeechToTextAgent


state = {
    "audio_path": "data/test_toplanti.wav",
    "transcript": ""
}

agent = SpeechToTextAgent()

result = agent.run(state)

print(result["transcript"])