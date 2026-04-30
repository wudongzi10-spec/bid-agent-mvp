from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from app.schemas import AnalyzeRequest, AnalyzeResponse
from app.orchestrator import run_bid_agents

app = FastAPI(title="智能投标辅助 Agent MVP", version="0.1.0")
BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

@app.get("/", response_class=HTMLResponse)
def index():
    return (BASE_DIR / "static" / "index.html").read_text(encoding="utf-8")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/analyze", response_model=AnalyzeResponse)
def analyze(payload: AnalyzeRequest):
    return run_bid_agents(payload)

@app.post("/api/analyze-file", response_model=AnalyzeResponse)
async def analyze_file(
    file: UploadFile = File(...),
    customer_industry: str = Form("通用"),
    project_scale: str = Form("中型"),
    technical_requirements: str = Form(""),
):
    raw = await file.read()
    text = raw.decode("utf-8", errors="ignore")
    return run_bid_agents(AnalyzeRequest(
        tender_text=text,
        customer_industry=customer_industry,
        project_scale=project_scale,
        technical_requirements=technical_requirements,
    ))

@app.post("/api/report", response_class=PlainTextResponse)
def report(payload: AnalyzeRequest):
    result = run_bid_agents(payload)
    issues = "\n".join([f"- [{i.severity}] {i.status}：{i.issue} 建议：{i.suggestion}" for i in result.compliance_issues]) or "- 暂无明显问题"
    actions = "\n".join([f"- {a}" for a in result.next_actions])
    return f"{result.proposal_markdown}\n\n# 合规风险清单\n{issues}\n\n# 评审结论\n{result.review_summary}\n\n# 下一步建议\n{actions}\n"
