# narrator.py
# AI 내레이션 생성: 로컬 Ollama 모델로 장면에 맞는 몰입형 내레이션을 만든다.

import ollama

MODEL = "qwen2.5:3b"

# 관람객 시점 선택지
PERSPECTIVES = {
    "목격자": "당신은 사건을 가까이에서 지켜보는 목격자입니다. 보고 들은 것을 생생하게 전합니다.",
    "참여자": "당신은 사건 속에 직접 뛰어든 참여자입니다. 행동하고 선택하는 입장에서 이야기합니다.",
    "인물 1인칭": "당신은 그 시대를 살아가는 한 인물입니다. 그 사람의 감정과 시선으로 이야기합니다.",
}

# 분량 선택지
LENGTHS = {
    "짧게": "3~4문장으로 짧고 강렬하게",
    "보통": "6~8문장 정도로",
    "길게": "10문장 이상으로 풍부하게",
}


def build_prompt(scene, perspective, length, tone):
    """장면 데이터와 선택값으로 AI에 보낼 프롬프트를 만든다."""
    perspective_desc = PERSPECTIVES.get(perspective, "")
    length_desc = LENGTHS.get(length, "6~8문장 정도로")

    system = (
        "당신은 박물관 몰입형 역사 전시(AR)를 위한 내레이션 작가입니다. "
        "관람객이 마치 그 시대 현장에 들어선 것처럼 느끼도록, "
        "2인칭('당신은...') 현재형의 몰입형 내레이션을 씁니다. "
        "역사적 배경에 충실하되, 교과서식 설명이 아니라 장면을 직접 체험하는 듯한 문장을 씁니다. "
        "반드시 한국어로만 작성하고, 다른 언어(중국어 등)를 절대 섞지 마세요. "
        "따옴표나 제목 없이 내레이션 본문만 출력하세요."
    )

    user = f"""다음 역사 장면의 몰입형 내레이션을 작성해 주세요.

[장면] {scene['title']}
[시대] {scene['era']}
[장소] {scene['place']}
[역사적 배경]
{scene['background']}

[관람객 시점] {perspective} — {perspective_desc}
[분량] {length_desc}
[분위기] {tone}

위 배경에 맞게, 관람객('당신')이 이 장면 속에 서 있는 것처럼 느껴지는
2인칭 현재형 내레이션을 한국어로 작성하세요."""

    return system, user


def generate_narration(scene, perspective="참여자", length="보통", tone="담담하고 진중한"):
    """Ollama를 호출해 내레이션을 생성한다."""
    system, user = build_prompt(scene, perspective, length, tone)

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        options={"temperature": 0.8},
    )
    return response["message"]["content"].strip()
