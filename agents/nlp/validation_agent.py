from agents.base_agent import BaseAgent


class ValidationAgent(BaseAgent):

    def run(self, state):

        tasks = state.get(
            "tasks",
            []
        )

        validated_tasks = []

        # -------------------------
        # DUPLICATE TRACKING
        # -------------------------

        seen_tasks = set()

        # -------------------------
        # GARBAGE PATTERNS
        # -------------------------

        garbage_patterns = [

            "halledelim",

            "bakarız",

            "konuşuruz",

            "vireye",

            "sprint planlaması",

            "not edelim",

            "değerlendiririz",

            "üzerinden geçelim",

            "bakalım",

            "görüşelim",

            "testlere yetiş",

            "bu durumu çöz"
        ]

        for task in tasks:

            task_text = (
                task.get(
                    "task",
                    ""
                )
                .strip()
            )

            # -------------------------
            # EMPTY TASK
            # -------------------------

            if not task_text:

                continue

            # -------------------------
            # SHORT TASK FILTER
            # -------------------------

            if len(task_text.split()) < 3:

                print(
                    "\nFILTERED SHORT TASK:"
                )

                print(task_text)

                continue

            # -------------------------
            # NORMALIZATION
            # -------------------------

            normalized_task = (

                task_text
                .lower()
                .replace(".", "")
                .replace(",", "")
                .replace("'", "")
                .strip()
            )

            # -------------------------
            # DUPLICATE FILTER
            # -------------------------

            if normalized_task in seen_tasks:

                print(
                    "\nDUPLICATE TASK:"
                )

                print(task_text)

                continue

            seen_tasks.add(
                normalized_task
            )

            # -------------------------
            # GARBAGE FILTER
            # -------------------------

            is_garbage = False

            for pattern in garbage_patterns:

                if pattern in normalized_task:

                    is_garbage = True
                    break

            if is_garbage:

                print(
                    "\nFILTERED GARBAGE TASK:"
                )

                print(task_text)

                continue

            # -------------------------
            # VALID TASK
            # -------------------------

            print(
                "\nVALID TASK:"
            )

            print(task_text)

            validated_tasks.append(
                task
            )

        state[
            "tasks"
        ] = validated_tasks

        return state