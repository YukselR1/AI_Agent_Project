import whisper

from config.settings import Settings


class WhisperService:

    _model = None

    def __init__(self):

        if WhisperService._model is None:

            WhisperService._model = whisper.load_model(
                Settings.WHISPER_MODEL,
                device=Settings.DEVICE
            )

    def transcribe(
        self,
        audio_path: str
    ) -> str:

        result = WhisperService._model.transcribe(
            audio_path,
            language="tr"
        )

        return result["text"]