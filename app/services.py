"""
LLM을 이용한 민원 처리 서비스
"""
import os
from openai import OpenAI
from app.config import DEPARTMENTS

# OpenAI 클라이언트 초기화
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "sk-your-key-here"))

def summarize_complaint(complaint_text: str) -> dict:
    """
    민원 내용을 요약하고 핵심 점들을 추출합니다.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": """당신은 한국 정부 민원 처리 전문가입니다. 
한국어로 민원 내용을 받으면 다음을 해주세요:
1. 민원의 핵심 요지를 100자 이내로 정리
2. 주요 문제점 3-5개를 마크다운 형식으로 나열
3. 민원 관련 키워드 3-5개 제시"""
                },
                {
                    "role": "user",
                    "content": f"다음 민원 내용을 정리해주세요:\n\n{complaint_text}"
                }
            ],
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"요약 처리 중 오류가 발생했습니다: {str(e)}"

def recommend_department(complaint_text: str) -> dict:
    """
    민원 내용을 분석하여 적절한 소관부서를 추천합니다.
    """
    try:
        # 부서 설명 생성
        departments_description = "\n".join([
            f"- {id_num}: {dept['name']} ({dept['description']})"
            for id_num, dept in enumerate(DEPARTMENTS.values(), 1)
        ])
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": f"""당신은 한국 정부 민원 라우팅 전문가입니다.
민원 내용을 받으면 가장 적절한 소관부서를 1개만 추천해주세요.

가능한 부서 목록:
{departments_description}

응답 형식:
부서번호: [번호]
부서명: [명칭]"""
                },
                {
                    "role": "user",
                    "content": f"다음 민원을 어느 부서에 접수해야 할까요?\n\n{complaint_text}"
                }
            ],
            temperature=0.3,
            max_tokens=200
        )
        
        response_text = response.choices[0].message.content
        
        # 응답에서 부서 번호 추출
        dept_number = extract_department_number(response_text)
        recommended_dept = list(DEPARTMENTS.values())[dept_number - 1] if 1 <= dept_number <= len(DEPARTMENTS) else list(DEPARTMENTS.values())[-1]
        
        return {
            "department": recommended_dept,
            "reason": response_text,
            "confidence": "높음"
        }
    except Exception as e:
        return {
            "department": list(DEPARTMENTS.values())[-1],
            "reason": f"오류 발생: {str(e)}",
            "confidence": "낮음"
        }

def extract_department_number(text: str) -> int:
    """
    응답 텍스트에서 부서 번호 추출
    """
    import re
    match = re.search(r'부서번호:\s*(\d+)', text)
    if match:
        return int(match.group(1))
    return len(DEPARTMENTS)

def process_complaint(complaint_text: str) -> dict:
    """
    민원을 종합적으로 처리합니다.
    1. 민원 요약
    2. 소관부서 추천
    """
    if not complaint_text or len(complaint_text.strip()) < 10:
        return {
            "status": "error",
            "message": "민원 내용이 너무 짧거나 비어있습니다."
        }
    
    summary = summarize_complaint(complaint_text)
    dept_recommendation = recommend_department(complaint_text)
    
    return {
        "status": "success",
        "summary": summary,
        "recommended_department": dept_recommendation,
        "all_departments": list(DEPARTMENTS.values())
    }
