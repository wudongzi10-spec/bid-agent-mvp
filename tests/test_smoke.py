from app.schemas import AnalyzeRequest
from app.orchestrator import run_bid_agents


def test_run_bid_agents_smoke():
    result = run_bid_agents(AnalyzeRequest(
        tender_text="投标人必须支持历史标书检索。评分项包括方案完整性、实施计划和数据安全。涉及客户数据时须提供日志审计和保密机制。",
        customer_industry="金融",
        project_scale="中型",
        technical_requirements="多Agent协同"
    ))
    assert result.requirements
    assert result.knowledge_hits
    assert "实施计划" in result.proposal_markdown
