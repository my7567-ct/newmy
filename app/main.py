"""
민원 요지 정리 및 소관부서 추천 서비스 - FastAPI 백엔드
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.services import process_complaint, summarize_complaint, recommend_department
from app.config import get_departments_list

# Pydantic 모델
class ComplaintRequest(BaseModel):
    content: str

class ComplaintResponse(BaseModel):
    status: str
    summary: str = None
    recommended_department: dict = None
    error_message: str = None

# FastAPI 앱 초기화
app = FastAPI(title="민원 처리 서비스", description="민원 요지 정리 및 소관부서 추천 API")

# CORS 설정 (프론트엔드에서 접근 가능하도록)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    """헬스 체크"""
    return {
        "status": "active",
        "message": "민원 처리 서비스가 정상 작동 중입니다."
    }

@app.get("/api/departments")
def get_departments():
    """모든 소관부서 조회"""
    return {
        "departments": get_departments_list(),
        "total": len(get_departments_list())
    }

@app.post("/api/process-complaint")
def process_complaint_endpoint(request: ComplaintRequest):
    """
    민원을 처리합니다.
    - 민원 내용 요약
    - 소관부서 추천
    """
    result = process_complaint(request.content)
    return result

@app.post("/api/summarize")
def summarize_endpoint(request: ComplaintRequest):
    """민원 내용을 요약합니다."""
    if not request.content or len(request.content.strip()) < 10:
        return {
            "status": "error",
            "message": "민원 내용이 너무 짧거나 비어있습니다."
        }
    
    summary = summarize_complaint(request.content)
    return {
        "status": "success",
        "summary": summary
    }

@app.post("/api/recommend-department")
def recommend_endpoint(request: ComplaintRequest):
    """민원을 분석하여 소관부서를 추천합니다."""
    if not request.content or len(request.content.strip()) < 10:
        return {
            "status": "error",
            "message": "민원 내용이 너무 짧거나 비어있습니다."
        }
    
    recommendation = recommend_department(request.content)
    return {
        "status": "success",
        "recommendation": recommendation
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
