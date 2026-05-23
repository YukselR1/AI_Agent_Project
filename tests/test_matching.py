from agents.nlp.speech_to_text_agent import (
    SpeechToTextAgent
)

from agents.nlp.task_extraction_agent import (
    TaskExtractionAgent
)

from agents.nlp.validation_agent import (
    ValidationAgent
)

from agents.decision.matching_agent import (
    MatchingAgent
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

matching_agent = MatchingAgent()


print("\n--- STT START ---")

state = stt_agent.run(state)

print("\nTRANSCRIPT:\n")
print(state["transcript"])


print("\n--- TASK EXTRACTION START ---")

state = task_agent.run(state)

print("\nEXTRACTED TASKS:\n")
print(state["tasks"])


print("\n--- VALIDATION START ---")

state = validation_agent.run(state)

print("\nVALIDATED TASKS:\n")
print(state["tasks"])


print("\n--- MATCHING START ---")

state = matching_agent.run(state)

print("\nMATCHED TASKS:\n")

for task in state["tasks"]:

    print(task)