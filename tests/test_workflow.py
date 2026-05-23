from agents.orchestration.meeting_workflow_agent import (
    MeetingWorkflowAgent
)


state = {

    "audio_path": "data/cleaned_test_toplanti.wav",

    "transcript": "",

    "corrected_transcript": "",

    "tasks": [],

    "decisions": [],

    "summary": "",

    "participants": [],

    "speaker_segments": [],

    "assignments": []
}


workflow = MeetingWorkflowAgent()

state = workflow.run(state)


print("\nFINAL TASKS:\n")

for task in state["tasks"]:

    print(task)


print("\nFINAL DECISIONS:\n")

for decision in state["decisions"]:

    print(decision)