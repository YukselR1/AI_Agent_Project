from agents.base_agent import BaseAgent

import re


class SourceGroundingAgent(BaseAgent):

    def split_sentences(
        self,
        text
    ):

        sentences = re.split(
            r'(?<=[.!?])\s+',
            text
        )

        cleaned = []

        for sentence in sentences:

            sentence = sentence.strip()

            if sentence:
                cleaned.append(sentence)

        return cleaned

    def run(self, state):

        transcript = state.get(
            "transcript",
            ""
        )

        tasks = state.get(
            "tasks",
            []
        )

        sentences = self.split_sentences(
            transcript
        )

        grounded_tasks = []

        for task in tasks:

            task_text = task.get(
                "task",
                ""
            ).lower()

            best_sentence = ""

            best_overlap = 0

            for sentence in sentences:

                sentence_lower = (
                    sentence.lower()
                )

                overlap = 0

                task_words = (
                    task_text.split()
                )

                for word in task_words:

                    if (
                        len(word) > 3
                        and
                        word in sentence_lower
                    ):

                        overlap += 1

                if overlap > best_overlap:

                    best_overlap = overlap

                    best_sentence = sentence

            task[
                "source_sentence"
            ] = best_sentence

            grounded_tasks.append(task)

        state["tasks"] = grounded_tasks

        return state