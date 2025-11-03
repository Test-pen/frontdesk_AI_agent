import atexit
import signal
import kb_agent
import logger
import os
import json
from dotenv import load_dotenv

load_dotenv()

KNOWLEDGE_BASE = os.environ["KNOWLEDGE_BASE_PATH"]


# Save the agent's knowledge base to disk
def save_knowledge_base() -> None:
    logger.info(f"Saving knowledge base to '{KNOWLEDGE_BASE}'.")
    with open(KNOWLEDGE_BASE, "w") as f:
        json.dump(kb_agent.knowledge_base, f, indent=2)


def cleanup():
    logger.info(f"Performing cleanup.")
    save_knowledge_base()


# NOTE: Register cleanup on exit
atexit.register(cleanup)


# NOTE: Trap cleanup on SIGINT and SIGTERM
def _signal_handler(signum, frame):
    cleanup()
    exit(0)


signal.signal(signal.SIGINT, _signal_handler)
signal.signal(signal.SIGTERM, _signal_handler)
