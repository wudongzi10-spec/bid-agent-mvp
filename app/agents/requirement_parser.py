from typing import List
from app.schemas import RequirementItem
from app.services.text_utils import split_sentences, contains_any

MANDATORY = ["必须", "应", "须", "不得", "不接受", "强制", "验收", "资质", "投标人"]
RISKY = ["罚", "违约", "保密", "数据", "安全", "源代码", "知识产权", "驻场", "响应时间", "SLA"]
SCORING = ["评分", "分值", "加分", "评审", "权重", "得分"]

def parse_requirements(tender_text: str) -> List[RequirementItem]:
    requirements: List[RequirementItem] = []
    for idx, sentence in enumerate(split_sentences(tender_text), start=1):
        category = "一般要求"
        priority = "普通"
        risk_level = "低"
        if contains_any(sentence, SCORING):
            category = "评分项"
            priority = "高"
        if contains_any(sentence, MANDATORY):
            category = "强制要求" if category == "一般要求" else category
            priority = "高"
        if contains_any(sentence, RISKY):
            risk_level = "高" if contains_any(sentence, ["违约", "罚", "源代码", "保密", "数据"]) else "中"
        if priority == "高" or risk_level in ("中", "高") or len(sentence) > 18:
            requirements.append(RequirementItem(
                id=f"R{len(requirements)+1:03d}",
                category=category,
                text=sentence,
                priority=priority,
                risk_level=risk_level,
            ))
    if not requirements:
        requirements.append(RequirementItem(id="R001", category="一般要求", text=tender_text[:180], priority="普通", risk_level="低"))
    return requirements[:30]
