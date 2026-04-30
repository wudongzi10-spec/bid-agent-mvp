from typing import List
from app.schemas import RequirementItem, KnowledgeHit


def generate_proposal(requirements: List[RequirementItem], hits: List[KnowledgeHit], industry: str, scale: str, tech: str) -> str:
    mandatory = [r for r in requirements if r.category == "强制要求"]
    scoring = [r for r in requirements if r.category == "评分项"]
    risks = [r for r in requirements if r.risk_level in ("中", "高")]
    refs = "\n".join([f"- {h.title}（{h.type}）：{h.content}" for h in hits])
    req_lines = "\n".join([f"- [{r.id}] {r.text}" for r in requirements[:12]])
    mandatory_lines = "\n".join([f"- {r.text}" for r in mandatory[:8]]) or "- 暂未识别到明确强制项，建议人工复核招标原文。"
    scoring_lines = "\n".join([f"- {r.text}" for r in scoring[:8]]) or "- 暂未识别到明确评分项，建议补充评分表后再次分析。"
    risk_lines = "\n".join([f"- {r.text}" for r in risks[:8]]) or "- 暂未识别到高风险条款。"

    return f"""# 智能投标辅助 Agent 系统投标初稿

## 1. 项目理解
本项目面向{industry}行业客户，项目规模为{scale}。根据招标文件解析，客户重点关注需求拆解、企业知识复用、方案快速生成、合规审查与跨团队协同效率提升。

### 关键需求摘录
{req_lines}

## 2. 总体技术方案
我方建议采用多 Agent 协作架构，构建从招标文件解析、知识召回、方案生成、合规校验到评审建议输出的闭环流程。系统核心包含：

- 需求解析 Agent：自动拆解评分项、强制要求、交付边界和潜在风险。
- 知识检索 Agent：从历史标书、产品文档、行业方案、合同条款和客户案例中召回可复用内容。
- 方案生成 Agent：结合客户行业、项目规模与技术要求生成技术方案、实施计划、服务承诺和差异化卖点。
- 合规审查 Agent：逐条比对招标要求，识别遗漏项、冲突条款和格式问题。
- 评审 Agent：汇总标书初稿、风险清单和修改建议，辅助销售、售前、法务和交付团队协同定稿。

## 3. 技术响应
客户技术要求：{tech or "招标文件未提供独立技术要求，系统已基于正文自动抽取。"}

平台将提供统一知识索引、权限隔离、日志审计、引用溯源、结构化工作流编排和人工复核入口。对于企业敏感资料，系统默认采用最小权限原则，确保知识召回、内容生成和审查留痕均可追踪。

## 4. 强制要求响应
{mandatory_lines}

我方承诺对上述强制要求逐条响应，并在最终投标文件中建立“要求-响应-证据材料”的映射表。

## 5. 评分项优化策略
{scoring_lines}

针对评分项，建议在最终文件中突出以下差异化能力：多 Agent 协同、企业知识召回、自动合规校验、风险预警、可溯源引用和团队协同工作台。

## 6. 实施计划
项目实施建议分六阶段推进：

1. 启动调研：梳理投标流程、历史资料、角色权限与成功标准。
2. 知识接入：导入历史标书、产品文档、行业方案、合同条款和客户案例。
3. Agent 编排：配置需求解析、检索、生成、审查和评审 Agent 的输入输出协议。
4. 试点验证：选择销售与售前团队进行灰度试运行，持续优化提示词、模板和规则。
5. 全量推广：接入更多业务线，沉淀行业化方案模板。
6. 运维优化：基于使用数据、命中率、遗漏率和人工修改率持续迭代。

## 7. 服务承诺
我方承诺提供上线支持、知识库维护指导、模型效果调优、用户培训和运维响应服务。对于关键投标节点，可提供专项保障机制，确保标书生成、合规检查和评审建议稳定输出。

## 8. 风险与需人工复核事项
{risk_lines}

## 9. 复用知识来源
{refs}
"""
