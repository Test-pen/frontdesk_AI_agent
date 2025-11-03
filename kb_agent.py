import json
import os
import logger
from sentence_transformers import SentenceTransformer, util
import torch
from typing import Tuple
from dotenv import load_dotenv

load_dotenv()

knowledge_base = {}
KNOWLEDGE_BASE = os.environ["KNOWLEDGE_BASE_PATH"]
model = SentenceTransformer("all-MiniLM-L6-v2")
THRESHOLD = 0.75
HELP_MESSAGE = "Let me check with my supervisor and get back to you."


def load_knowledge_base() -> None:
    if not os.path.exists(KNOWLEDGE_BASE):
        return
    logger.info(f"Loading knowledge base from '{KNOWLEDGE_BASE}'.")
    with open(KNOWLEDGE_BASE, "r") as f:
        global knowledge_base
        knowledge_base = json.load(f)


def handle_question(question: str) -> Tuple[str, bool]:
    if not knowledge_base:
        return HELP_MESSAGE, True

    question = question.strip().lower()

    kb_keys = list(knowledge_base.keys())
    if not kb_keys:
        return HELP_MESSAGE, True

    kb_embeddings = model.encode(kb_keys, convert_to_tensor=True)
    question_embedding = model.encode(question, convert_to_tensor=True)

    scores = util.cos_sim(question_embedding, kb_embeddings)[0]
    best_score, best_idx = torch.max(scores, dim=0)

    if best_score >= THRESHOLD:
        key = kb_keys[best_idx]
        return knowledge_base[key], False

    return HELP_MESSAGE, True


# 💾 Step 8: Persist learned answers
def save_knowledge_base() -> None:
    """Save the updated knowledge base to JSON file."""
    with open(KNOWLEDGE_BASE, "w") as f:
        json.dump(knowledge_base, f, indent=2)
    logger.info("Knowledge base saved successfully.")


def add_to_knowledge_base(question: str, answer: str) -> None:
    """Add a new Q&A pair and persist it."""
    global knowledge_base
    knowledge_base[question.strip().lower()] = answer.strip()
    save_knowledge_base()
    logger.info(f"Added new knowledge: '{question}' -> '{answer}'")
