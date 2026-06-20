# app.py
# Step Into History — 역사 내레이션 생성기 (Streamlit)
# 역사 장면을 고르면 로컬 AI가 몰입형 내레이션을 생성합니다.

import streamlit as st

from scenes import SCENES, get_scene
from narrator import generate_narration, PERSPECTIVES, LENGTHS, MODEL

st.set_page_config(page_title="Step Into History", page_icon="🏯")

st.title("🏯 Step Into History")
st.caption("AI 글래스 기반 몰입형 역사 전시 — 내레이션 생성 데모")

st.write(
    "역사 장면을 고르면, 로컬 AI가 관람객이 그 현장에 들어선 듯한 "
    "**몰입형 내레이션**을 생성합니다. AR 전시에 들어갈 콘텐츠를 만드는 엔진입니다."
)

# --- 장면 선택 ---
scene_titles = {s["title"]: s["id"] for s in SCENES}
selected_title = st.selectbox("역사 장면 선택", list(scene_titles.keys()))
scene = get_scene(scene_titles[selected_title])

# 선택한 장면의 자체 데이터(배경) 보여주기
with st.expander("이 장면의 역사적 배경 보기", expanded=True):
    st.markdown(f"**시대** · {scene['era']}")
    st.markdown(f"**장소** · {scene['place']}")
    st.markdown(f"**주요 인물** · {', '.join(scene['figures'])}")
    st.write(scene["background"])
    st.info(scene["role_hint"])

# --- 옵션 ---
col1, col2 = st.columns(2)
with col1:
    perspective = st.radio("관람객 시점", list(PERSPECTIVES.keys()), index=1)
with col2:
    length = st.radio("분량", list(LENGTHS.keys()), index=1)

tone = st.text_input("분위기 (자유 입력)", value="담담하고 진중한")

# --- 생성 ---
if st.button("✨ 내레이션 생성", type="primary"):
    try:
        with st.spinner("AI가 내레이션을 쓰는 중..."):
            narration = generate_narration(scene, perspective, length, tone)
        st.session_state["narration"] = narration
        st.session_state["scene_title"] = scene["title"]
    except Exception as e:
        st.error(
            "AI 호출에 실패했어요. 아래를 확인하세요:\n\n"
            "1. Docker Desktop이 실행 중인지\n"
            "2. Ollama 컨테이너가 켜져 있는지 ( docker start ollama )\n"
            f"3. 모델이 받아져 있는지 ( docker exec -it ollama ollama pull {MODEL} )\n\n"
            f"에러 내용: {e}"
        )

# --- 결과 출력 ---
if "narration" in st.session_state:
    st.divider()
    st.subheader(f"📜 {st.session_state['scene_title']}")
    st.write(st.session_state["narration"])
    st.download_button(
        "내레이션 저장 (.txt)",
        data=st.session_state["narration"],
        file_name="narration.txt",
        mime="text/plain",
    )
