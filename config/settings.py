import os

from dotenv import load_dotenv


load_dotenv()


class Settings:

    HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_TOKEN")

    OLLAMA_MODEL = os.getenv(
        "OLLAMA_MODEL",
        "gemma3:4b"
    )

    WHISPER_MODEL = os.getenv(
        "WHISPER_MODEL",
        "small"
    )

    DEVICE = os.getenv(
        "DEVICE",
        "cuda"
    )