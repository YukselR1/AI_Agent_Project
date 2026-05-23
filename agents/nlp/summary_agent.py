from agents.base_agent import BaseAgent

from services.ollama_service import OllamaService


class SummaryAgent(BaseAgent):

    def __init__(self):

        self.ollama_service = OllamaService()

    def run(self, state):

        transcript = state["transcript"]

        prompt = f"""
        Sen profesyonel bir toplantı analiz sistemisin.

        Aşağıdaki toplantıyı:

        - kısa
        - teknik
        - profesyonel

        şekilde özetle.

        Toplantı:
        {transcript}
        """

        summary = self.ollama_service.generate(prompt)

        state["summary"] = summary

        return state