from agents.base_agent import BaseAgent


class TranscriptCorrectionAgent(
    BaseAgent
):

    def __init__(self):

        self.correction_dictionary = {

            "Bakent": "Backend",

            "Rigt": "React",

            "elastik sörç":
            "Elasticsearch",

            "C-I-C-D":
            "CI/CD",

            "Livesum Maria gent":
            "LiveSummaryAgent",

            "reyaltime interligence":
            "Realtime Intelligence",

            "Emotyon":
            "Emotion",

            "sasa gen":
            "session"
        }

    def run(self, state):

        transcript = state["transcript"]

        for wrong, correct in (

            self.correction_dictionary.items()
        ):

            transcript = transcript.replace(
                wrong,
                correct
            )

        state["corrected_transcript"] = (
            transcript
        )

        return state