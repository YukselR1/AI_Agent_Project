from agents.nlp.speech_to_text_agent import (
    SpeechToTextAgent
)

from agents.nlp.transcript_correction_agent import (
    TranscriptCorrectionAgent
)

from agents.nlp.context_recovery_agent import (
    ContextRecoveryAgent
)

from agents.nlp.task_extraction_agent import (
    TaskExtractionAgent
)

from agents.nlp.validation_agent import (
    ValidationAgent
)

from agents.nlp.intent_agent import (
    IntentAgent
)

from agents.nlp.decision_extraction_agent import (
    DecisionExtractionAgent
)

from agents.decision.department_matcher_agent import (
    DepartmentMatcherAgent
)

from agents.decision.role_matcher_agent import (
    RoleMatcherAgent
)

from agents.decision.explicit_assignment_agent import (
    ExplicitAssignmentAgent
)

from agents.decision.matching_agent import (
    MatchingAgent
)

from agents.nlp.decision_normalization_agent import (
    DecisionNormalizationAgent
)
from agents.nlp.deadline_resolver_agent import (
    DeadlineResolverAgent
)
from agents.nlp.source_grounding_agent import (
    SourceGroundingAgent
)
class MeetingWorkflowAgent:

    def __init__(self):

        self.stt_agent = (
            SpeechToTextAgent()
        )

        self.correction_agent = (
            TranscriptCorrectionAgent()
        )

        self.context_agent = (
            ContextRecoveryAgent()
        )

        self.task_agent = (
            TaskExtractionAgent()
        )

        self.validation_agent = (
            ValidationAgent()
        )

        self.intent_agent = (
            IntentAgent()
        )

        self.decision_agent = (
            DecisionExtractionAgent()
        )

        self.department_agent = (
            DepartmentMatcherAgent()
        )

        self.role_agent = (
            RoleMatcherAgent()
        )

        self.explicit_agent = (
            ExplicitAssignmentAgent()
        )

        self.matching_agent = (
            MatchingAgent()
        )
        self.decision_normalization_agent = (
            DecisionNormalizationAgent()
        )
        self.deadline_resolver_agent = (
            DeadlineResolverAgent()
        )
        self.source_grounding_agent = (
            SourceGroundingAgent()
        )
    def run(self, state):

        # -------------------------
        # STT
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print("SpeechToTextAgent")

            state = self.stt_agent.run(
                state
            )

            print("\nSTT SUCCESS")

        except Exception as e:

            print("\nSTT ERROR:")
            print(e)

            raise

        # -------------------------
        # TRANSCRIPT CORRECTION
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print(
                "TranscriptCorrectionAgent"
            )

            state = (
                self.correction_agent.run(
                    state
                )
            )

            print(
                "\nCORRECTION SUCCESS"
            )

        except Exception as e:

            print(
                "\nCORRECTION ERROR:"
            )

            print(e)

            raise

        # -------------------------
        # CONTEXT RECOVERY
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print(
                "ContextRecoveryAgent"
            )

            state = (
                self.context_agent.run(
                    state
                )
            )

            print(
                "\nCONTEXT RECOVERY SUCCESS"
            )

        except Exception as e:

            print(
                "\nCONTEXT RECOVERY ERROR:"
            )

            print(e)

            raise

        # -------------------------
        # TASK EXTRACTION
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print(
                "TaskExtractionAgent"
            )

            state = self.task_agent.run(
                state
            )

            print(
                "\nTASK EXTRACTION SUCCESS"
            )

        except Exception as e:

            print(
                "\nTASK EXTRACTION ERROR:"
            )

            print(e)

            raise
        # -------------------------
        # SOURCE GROUNDING
        # -------------------------

        print("\n[WORKFLOW]")
        print("SourceGroundingAgent")

        state = (
            self.source_grounding_agent
            .run(state)
        )

        print(
            "\nSOURCE GROUNDING SUCCESS"
        )
        # -------------------------
        # VALIDATION
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print("ValidationAgent")

            state = (
                self.validation_agent.run(
                    state
                )
            )

            print(
                "\nVALIDATION SUCCESS"
            )

        except Exception as e:

            print(
                "\nVALIDATION ERROR:"
            )

            print(e)

            raise
        # -------------------------
        # DEADLINE RESOLUTION
        # -------------------------

        print("\n[WORKFLOW]")
        print("DeadlineResolverAgent")

        state = (
            self.deadline_resolver_agent
            .run(state)
        )

        print(
            "\nDEADLINE RESOLUTION SUCCESS"
        )
        # -------------------------
        # INTENT ANALYSIS
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print("IntentAgent")

            state = (
                self.intent_agent.run(
                    state
                )
            )

            print(
                "\nINTENT ANALYSIS SUCCESS"
            )

        except Exception as e:

            print(
                "\nINTENT ANALYSIS ERROR:"
            )

            print(e)

            raise

        # -------------------------
        # DECISION EXTRACTION
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print(
                "DecisionExtractionAgent"
            )

            state = (
                self.decision_agent.run(
                    state
                )
            )

            print(
                "\nDECISION EXTRACTION SUCCESS"
            )

        except Exception as e:

            print(
                "\nDECISION EXTRACTION ERROR:"
            )

            print(e)

            raise

        # -------------------------
        # DEPARTMENT MATCH
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print(
                "DepartmentMatcherAgent"
            )

            state = (
                self.department_agent.run(
                    state
                )
            )

            print(
                "\nDEPARTMENT MATCH SUCCESS"
            )

        except Exception as e:

            print(
                "\nDEPARTMENT MATCH ERROR:"
            )

            print(e)

            raise

        # -------------------------
        # ROLE MATCH
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print(
                "RoleMatcherAgent"
            )

            state = (
                self.role_agent.run(
                    state
                )
            )

            print(
                "\nROLE MATCH SUCCESS"
            )

        except Exception as e:

            print(
                "\nROLE MATCH ERROR:"
            )

            print(e)

            raise

        # -------------------------
        # EXPLICIT ASSIGNMENT
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print(
                "ExplicitAssignmentAgent"
            )

            state = (
                self.explicit_agent.run(
                    state
                )
            )

            print(
                "\nEXPLICIT ASSIGNMENT SUCCESS"
            )

        except Exception as e:

            print(
                "\nEXPLICIT ASSIGNMENT ERROR:"
            )

            print(e)

            raise

        # -------------------------
        # FINAL MATCHING
        # -------------------------

        try:

            print("\n[WORKFLOW]")
            print("MatchingAgent")

            state = (
                self.matching_agent.run(
                    state
                )
            )

            print(
                "\nMATCHING SUCCESS"
            )

        except Exception as e:

            print(
                "\nMATCHING ERROR:"
            )

            print(e)

            raise

        return state