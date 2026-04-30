import json
from pathlib import Path
from typing import List
from app.schemas import KnowledgeHit, RequirementItem
from app.services.text_utils import cosine_similarity

KB_PATH = Path(__file__).resolve().parents[1] / "data" / "knowledge_base.json"

def load_kb():
    return json.loads(KB_PATH.read_text(encoding="utf-8"))

def retrieve(requirements: List[RequirementItem], industry: str, top_k: int = 5) -> List[KnowledgeHit]:
    query = "\n".join([r.text for r in requirements]) + "\n" + industry
    hits = []
    for item in load_kb():
        score = cosine_similarity(query, item["content"] + " " + item["title"])
        if item.get("industry") in (industry, "通用"):
            score += 0.08
        hits.append(KnowledgeHit(
            id=item["id"], title=item["title"], type=item["type"],
            score=round(score, 4), content=item["content"]
        ))
    return sorted(hits, key=lambda x: x.score, reverse=True)[:top_k]
