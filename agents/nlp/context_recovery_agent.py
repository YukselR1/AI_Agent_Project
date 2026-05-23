from agents.base_agent import BaseAgent


class ContextRecoveryAgent(BaseAgent):

    def run(self, state):

        transcript = state.get(
            "transcript",
            ""
        )

        # -------------------------
        # BASİT STABİL CHUNKING
        # -------------------------

        raw_chunks = transcript.split(".")

        context_chunks = []

        for chunk in raw_chunks:

            cleaned_chunk = chunk.strip()

            if len(cleaned_chunk) < 15:
                continue

            context_chunks.append(
                cleaned_chunk
            )

        state[
            "context_chunks"
        ] = context_chunks

        return state