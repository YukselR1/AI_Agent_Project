from typing import TypedDict
from typing import List
from typing import Dict
from typing import Any


class MeetingState(TypedDict):

    audio_path: str

    transcript: str

    summary: str

    tasks: List[Dict[str, Any]]

    employees: List[Dict[str, Any]]