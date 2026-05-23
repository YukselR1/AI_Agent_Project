from agents.base_agent import BaseAgent

from services.whisper_service import WhisperService


class SpeechToTextAgent(BaseAgent):

    def __init__(self):

        self.whisper_service = WhisperService()

    def run(self, state):

        transcript = self.whisper_service.transcribe(
            state["audio_path"]
        )

        state["transcript"] = transcript

        return state