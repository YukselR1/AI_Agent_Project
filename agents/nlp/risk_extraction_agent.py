from agents.base_agent import BaseAgent


class RiskExtractionAgent(
    BaseAgent
):

    def run(self, state):

        risks = []

        remaining_tasks = []

        for task in state["tasks"]:

            if task.get(
                "intent"
            ) == "RISK":

                risks.append(task)

            else:

                remaining_tasks.append(task)

        state["tasks"] = (
            remaining_tasks
        )

        state["risks"] = (
            risks
        )

        return state