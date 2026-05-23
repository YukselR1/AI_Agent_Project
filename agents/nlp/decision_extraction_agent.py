from agents.base_agent import BaseAgent


class DecisionExtractionAgent(
    BaseAgent
):

    def run(self, state):

        tasks = []

        decisions = []

        risks = []

        for item in state["tasks"]:

            intent = item.get(
                "intent",
                "TASK"
            )

            if intent == "DECISION":

                decisions.append(item)

            elif intent == "RISK":

                risks.append(item)

            elif intent == "TASK":

                tasks.append(item)

        state["tasks"] = tasks

        state["decisions"] = decisions

        state["risks"] = risks

        return state