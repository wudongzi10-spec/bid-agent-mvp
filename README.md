# 智能投标辅助 Agent 系统 MVP

这是一个可本地运行的 MVP，演示面向企业销售与售前团队的“智能投标辅助 Agent 系统”。它采用多 Agent 协作流程：需求解析、知识检索、方案生成、合规审查、最终评审。

## 功能

- 粘贴招标文件文本并一键分析
- 自动拆解评分项、强制要求、潜在风险
- 从内置企业知识库召回可复用资料
- 生成标书初稿，包括项目理解、技术方案、实施计划、服务承诺、风险提示
- 自动生成合规风险清单和修改建议
- 前端可视化展示 Agent 执行轨迹
- 支持下载 Markdown 报告

## 快速启动

```bash
cd bid-agent-mvp
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
./run.sh
```

访问：<http://localhost:8000>

## API

### 健康检查

```bash
curl http://localhost:8000/health
```

### 多 Agent 分析

```bash
curl -X POST http://localhost:8000/api/analyze \
  -H 'Content-Type: application/json' \
  -d '{
    "tender_text":"本项目要求建设智能投标辅助系统，投标人必须支持历史标书检索、合规检查和服务承诺。",
    "customer_industry":"金融",
    "project_scale":"中型",
    "technical_requirements":"多Agent协同、权限隔离、日志审计"
  }'
```

## 目录结构

```text
app/
  main.py                     FastAPI 入口
  orchestrator.py             多 Agent 编排器
  schemas.py                  数据模型
  agents/
    requirement_parser.py     需求解析 Agent
    knowledge_retriever.py    知识检索 Agent
    proposal_generator.py     方案生成 Agent
    compliance_reviewer.py    合规审查 Agent
    final_reviewer.py         评审 Agent
  services/text_utils.py      文本切分与相似度计算
  data/knowledge_base.json    内置示例知识库
  static/index.html           Web UI
```

## MVP 边界

当前版本为了保证开箱即用，默认使用规则、关键词和轻量相似度算法，不依赖外部 LLM API。生产化时建议增强：

- 接入真实文档解析：PDF/DOCX/OCR/表格抽取
- 接入向量数据库：Milvus、Qdrant、pgvector、Elasticsearch
- 接入企业 SSO、权限系统和审计日志
- 使用真实 LLM 执行长链推理和生成
- 引入人工审批工作流、模板库和版本管理
- 将合规规则沉淀为可配置规则引擎

## License

MIT
