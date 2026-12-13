import os


def env(key: str, default: str = "") -> str:
    return os.environ.get(key, default)


IG_ACCESS_TOKEN = env("IG_ACCESS_TOKEN")
IG_USER_ID = env("IG_USER_ID")
TELEGRAM_BOT_TOKEN = env("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = env("TELEGRAM_CHAT_ID")
GITHUB_TOKEN = env("GITHUB_TOKEN")
GITHUB_REPOSITORY = env("GITHUB_REPOSITORY", "iamsamayrainaunofficial-sudo/Instagram-")
NVIDIA_API_KEY = env("NVIDIA_API_KEY")
GEMINI_API_KEY = env("GEMINI_API_KEY")
GROQ_API_KEY = env("GROQ_API_KEY")
MISTRAL_API_KEY = env("MISTRAL_API_KEY")

AUTO_POST = env("CLIPAGENTS_AUTO_POST", "1") == "1"
GRAPH = "https://graph.facebook.com/v21.0"
IST = 5 * 60 + 30  # UTC offset minutes
