import os

# =====================================================
# PROJECT PATHS
# =====================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

AUDIO_DIR = os.path.join(BASE_DIR, "audio")
LOG_DIR = os.path.join(BASE_DIR, "logs")
SESSION_DIR = os.path.join(BASE_DIR, "sessions")

os.makedirs(AUDIO_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(SESSION_DIR, exist_ok=True)

INPUT_AUDIO = os.path.join(
    AUDIO_DIR,
    "input.wav"
)

# =====================================================
# AUDIO
# =====================================================

SAMPLE_RATE = 16000

CHANNELS = 1

CHUNK_SIZE = 1024

SILENCE_THRESHOLD = 0.01

SILENCE_DURATION = 1.0

MAX_RECORD_SECONDS = 30

# =====================================================
# WHISPER
# =====================================================

WHISPER_MODEL = "base.en"

WHISPER_LANGUAGE = "en"

# =====================================================
# OLLAMA
# =====================================================

OLLAMA_BASE_URL = "http://localhost:11434"

OLLAMA_MODEL = "qwen2.5:1.5b"

# =====================================================
# LOG
# =====================================================

LOG_FILE = os.path.join(
    LOG_DIR,
    "conversation.log"
)