from typing import List
from app.schemas import ComplianceIssue, RequirementItem, KnowledgeHit


def summarize(requirements: List[RequirementItem], hits: List[KnowledgeHit], issues: List[ComplianceIssue]) -> tuple[str, list[str]]:
    high_risks = [r for r in requirements if r.risk_level == "高"]
    severe = [i for i in issues if i.severity == "高"]
    summary = (
        f"本次共解析出 {len(requirements)} 条需求，召回 {len(hits)} 条可复用知识，"
        f"识别 {len(high_risks)} 条高风险招标条款，合规审查发现 {len(issues)} 个待处理问题。"
    )
    actions = [
        "由售前负责人确认技术方案章节是否覆盖全部评分项。",
        "由法务复核保密、违约、知识产权、数据安全相关条款。",
        "补充客户行业案例、产品截图、成功指标和验收标准。",
        "将最终标书建立“招标要求-响应章节-证据附件”映射表。",
    ]
    if severe:
        actions.insert(0, "优先处理高严重级别合规问题，避免废标或重大扣分。")
    return summary, actions
