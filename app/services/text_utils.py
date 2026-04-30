import math
import re
from collections import Counter
from typing import Iterable, List

STOPWORDS = set("的 了 和 与 及 或 在 对 为 是 有 需 要 应 将 项目 系统 平台 服务 能力 方案 进行 支持".split())

def split_sentences(text: str) -> List[str]:
    parts = re.split(r"[。；;\n]+", text)
    return [p.strip() for p in parts if len(p.strip()) >= 6]

def tokenize(text: str) -> List[str]:
    latin = re.findall(r"[a-zA-Z0-9_\-]+", text.lower())
    chinese = re.findall(r"[\u4e00-\u9fff]{2,}", text)
    chars = []
    for chunk in chinese:
        chars.extend([chunk[i:i+2] for i in range(max(0, len(chunk)-1))])
    return [t for t in latin + chars if t not in STOPWORDS]

def cosine_similarity(a: str, b: str) -> float:
    ca, cb = Counter(tokenize(a)), Counter(tokenize(b))
    if not ca or not cb:
        return 0.0
    common = set(ca) & set(cb)
    dot = sum(ca[t] * cb[t] for t in common)
    na = math.sqrt(sum(v*v for v in ca.values()))
    nb = math.sqrt(sum(v*v for v in cb.values()))
    return round(dot / (na * nb), 4) if na and nb else 0.0

def contains_any(text: str, keywords: Iterable[str]) -> bool:
    return any(k in text for k in keywords)
