"""
소관부서 카테고리 정의 및 설정
"""

DEPARTMENTS = {
    "교육": {
        "id": "education",
        "name": "교육청",
        "keywords": ["학교", "수업", "학생", "교사", "입학", "등록금", "교육", "학원", "성적"],
        "description": "학교, 학생, 교육 관련 민원",
        "contact": "교육청 민원실"
    },
    "안전": {
        "id": "police",
        "name": "경찰청",
        "keywords": ["사건", "사고", "경찰", "범죄", "도둑", "폭력", "교통", "사기", "성범죄"],
        "description": "치안 및 범죄 관련 민원",
        "contact": "경찰청 민원실"
    },
    "환경": {
        "id": "environment",
        "name": "환경부",
        "keywords": ["환경", "공해", "오염", "쓰레기", "재활용", "수질", "대기", "폐기물"],
        "description": "환경 오염 및 보호 관련 민원",
        "contact": "환경부 민원실"
    },
    "노동": {
        "id": "labor",
        "name": "고용노동부",
        "keywords": ["급여", "임금", "노동", "해고", "계약", "근로", "퇴직", "보험", "야근", "부당해고"],
        "description": "노동 및 고용 관련 민원",
        "contact": "고용노동부 민원실"
    },
    "복지": {
        "id": "welfare",
        "name": "보건복지부",
        "keywords": ["건강", "의료", "병원", "보험", "노인", "아동", "장애", "복지", "약사", "의사"],
        "description": "보건 및 복지 관련 민원",
        "contact": "보건복지부 민원실"
    },
    "교통": {
        "id": "transport",
        "name": "국토교통부",
        "keywords": ["도로", "버스", "기차", "택시", "주차", "건설", "부동산", "주택", "교통"],
        "description": "교통 및 건설 관련 민원",
        "contact": "국토교통부 민원실"
    },
    "농업": {
        "id": "agriculture",
        "name": "농림축산식품부",
        "keywords": ["농업", "식품", "축산", "농사", "곡식", "과수", "축사", "먹이"],
        "description": "농림축산 및 식품 관련 민원",
        "contact": "농림축산식품부 민원실"
    },
    "문화": {
        "id": "culture",
        "name": "문화체육관광부",
        "keywords": ["문화", "예술", "스포츠", "체육", "관광", "유산", "음악", "영화"],
        "description": "문화체육관광 관련 민원",
        "contact": "문화체육관광부 민원실"
    },
    "금융": {
        "id": "finance",
        "name": "금융감독원",
        "keywords": ["은행", "대출", "금융", "사기", "투자", "주식", "보증", "채권", "부정거래"],
        "description": "금융 사기 및 부정거래 관련 민원",
        "contact": "금융감독원 민원실"
    },
    "기타": {
        "id": "other",
        "name": "일반 민원",
        "keywords": [],
        "description": "기타 민원",
        "contact": "중앙민원실"
    }
}

def get_departments_list():
    """부서 목록 반환"""
    return list(DEPARTMENTS.values())

def get_department_by_id(dept_id):
    """ID로 부서 조회"""
    for dept in DEPARTMENTS.values():
        if dept["id"] == dept_id:
            return dept
    return None
