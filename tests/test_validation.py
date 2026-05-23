from agents.nlp.speech_to_text_agent import (
    SpeechToTextAgent
)

from agents.nlp.task_extraction_agent import (
    TaskExtractionAgent
)

from agents.nlp.validation_agent import (
    ValidationAgent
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

validation_agent = ValidationAgent()


state = stt_agent.run(state)

state = task_agent.run(state)

state = validation_agent.run(state)


print("\nVALIDATED TASKS:\n")

for task in state["tasks"]:

    print(task)