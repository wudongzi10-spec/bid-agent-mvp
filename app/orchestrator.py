from app.schemas import AnalyzeRequest, AnalyzeResponse, AgentTrace
from app.agents.requirement_parser import parse_requirements
from app.agents.knowledge_retriever import retrieve
from app.agents.proposal_generator import generate_proposal
from app.agents.compliance_reviewer import review
from app.agents.final_reviewer import summarize


def run_bid_agents(req: AnalyzeRequest) -> AnalyzeResponse:
    traces = []
    requirements = parse_requirements(req.tender_text)
    traces.append(AgentTrace(agent="需求解析 Agent", summary=f"解析出 {len(requirements)} 条结构化需求", output={"requirements": [r.model_dump() for r in requirements]}))

    hits = retrieve(requirements, req.customer_industry)
    traces.append(AgentTrace(agent="知识检索 Agent", summary=f"召回 {len(hits)} 条知识片段", output={"hits": [h.model_dump() for h in hits]}))

    proposal = generate_proposal(requirements, hits, req.customer_industry, req.project_scale, req.technical_requirements)
    traces.append(AgentTrace(agent="方案生成 Agent", summary="生成技术方案、实施计划、服务承诺和卖点初稿", output={"chars": len(proposal)}))

    issues = review(requirements, proposal)
    traces.append(AgentTrace(agent="合规审查 Agent", summary=f"发现 {len(issues)} 个待处理问题", output={"issues": [i.model_dump() for i in issues]}))

    summary, actions = summarize(requirements, hits, issues)
    traces.append(AgentTrace(agent="评审 Agent", summary=summary, output={"next_actions": actions}))

    return AnalyzeResponse(
        requirements=requirements,
        knowledge_hits=hits,
        proposal_markdown=proposal,
        compliance_issues=issues,
        review_summary=summary,
        next_actions=actions,
        traces=traces,
    )
