from agents.base_agent import BaseAgent


class DecisionNormalizationAgent(
    BaseAgent
):

    def run(self, state):

        normalized_decisions = []

        for decision in state["decisions"]:

            decision_text = decision[
                "task"
            ]

            category = (
                "General"
            )

            lower_text = (
                decision_text.lower()
            )

            # -------------------
            # CATEGORY DETECTION
            # -------------------

            if any(

                keyword in lower_text

                for keyword in [

                    "gpu",
                    "server",
                    "infrastructure",
                    "ci/cd"
                ]
            ):

                category = (
                    "Infrastructure Policy"
                )

            elif any(

                keyword in lower_text

                for keyword in [

                    "security",
                    "kvkk",
                    "penetration"
                ]
            ):

                category = (
                    "Security Policy"
                )

            normalized_decisions.append({

                "decision":
                decision_text,

                "category":
                category,

                "priority":
                "HIGH"
            })

        state["decisions"] = (
            normalized_decisions
        )

        return state