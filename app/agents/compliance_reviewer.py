from typing import List
from app.schemas import RequirementItem, ComplianceIssue


def review(requirements: List[RequirementItem], proposal: str) -> List[ComplianceIssue]:
    issues: List[ComplianceIssue] = []
    for req in requirements:
        hit = any(token in proposal for token in req.text[:30].split()) or req.id in proposal
        if not hit and req.priority == "高":
            issues.append(ComplianceIssue(
                requirement_id=req.id,
                status="可能遗漏",
                severity="高" if req.risk_level == "高" else "中",
                issue=f"高优先级要求未在初稿中发现明确响应：{req.text[:80]}",
                suggestion="在技术响应或商务响应章节补充逐条响应，并引用证据材料。",
            ))
    needed_sections = ["实施计划", "服务承诺", "风险", "强制要求"]
    for section in needed_sections:
        if section not in proposal:
            issues.append(ComplianceIssue(
                requirement_id="DOC",
                status="格式问题",
                severity="中",
                issue=f"初稿缺少{section}相关章节。",
                suggestion=f"补充“{section}”章节，保持投标文件结构完整。",
            ))
    return issues
