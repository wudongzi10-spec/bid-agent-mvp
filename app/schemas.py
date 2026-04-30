from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class AnalyzeRequest(BaseModel):
    tender_text: str = Field(..., min_length=20, description="招标文件或需求文本")
    customer_industry: str = Field(default="通用")
    project_scale: str = Field(default="中型")
    technical_requirements: str = Field(default="")

class RequirementItem(BaseModel):
    id: str
    category: str
    text: str
    priority: str
    risk_level: str

class KnowledgeHit(BaseModel):
    id: str
    title: str
    type: str
    score: float
    content: str

class ComplianceIssue(BaseModel):
    requirement_id: str
    status: str
    severity: str
    issue: str
    suggestion: str

class AgentTrace(BaseModel):
    agent: str
    summary: str
    output: Dict

class AnalyzeResponse(BaseModel):
    requirements: List[RequirementItem]
    knowledge_hits: List[KnowledgeHit]
    proposal_markdown: str
    compliance_issues: List[ComplianceIssue]
    review_summary: str
    next_actions: List[str]
    traces: List[AgentTrace]
