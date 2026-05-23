from agents.nlp.speech_to_text_agent import SpeechToTextAgent

from agents.nlp.task_extraction_agent import (
    TaskExtractionAgent
)


state = {

    "audio_path": "data/cleaned_test_toplanti.wav",

    "transcript": "",

    "summary": "",

    "tasks": [],

    "employees": []
}


stt_agent = SpeechToTextAgent()

task_agent = TaskExtractionAgent()


state = stt_agent.run(state)

state = task_agent.run(state)


print("\nTASKS:\n")

print(state["tasks"])