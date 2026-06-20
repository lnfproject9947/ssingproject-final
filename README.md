# Step Into History — 역사 내레이션 생성기

AI 글래스 기반 몰입형 역사 전시 콘텐츠 프로젝트의 **구현물(데모)**입니다.
역사 장면을 고르면 로컬 AI가 관람객이 현장에 들어선 듯한 **몰입형 내레이션**을 생성합니다.

- **플랫폼**: Streamlit (웹)
- **AI 기능**: 로컬 LLM(Ollama, qwen2.5:3b)로 내레이션 텍스트 생성
- **데이터**: 전주 지역사를 직접 정리한 역사 장면 데이터 (자체 제작)

---

## 실행 방법 (Windows)

### 0. 준비물
- Python 설치
- Docker Desktop 실행 + Ollama 컨테이너 (3·4·5주차에서 쓰던 그거)

### 1. 압축 풀기 (명령 프롬프트 cmd 에서)
```
cd %USERPROFILE%\Downloads
tar -xf history_narration.zip -C C:\
```
→ `C:\history_narration` 폴더가 생깁니다.

### 2. 폴더로 이동 + 가상환경 만들기
```
cd C:\history_narration
python -m venv venv
venv\Scripts\activate
```

### 3. 필요한 도구 설치 (한 번만)
```
pip install -r requirements.txt
```

### 4. Ollama 준비
```
docker start ollama
docker exec -it ollama ollama pull qwen2.5:3b
```
(모델이 이미 있으면 "already exists"가 뜨고 넘어갑니다.)

### 5. 실행
```
streamlit run app.py
```
→ 브라우저가 자동으로 열립니다. 장면을 고르고 **내레이션 생성**을 누르세요.

### 끌 때
터미널에서 `Ctrl + C`.

---

## 파일 설명 (한 줄씩)

- **app.py** — Streamlit 화면. 장면·시점·분량을 고르고 결과를 보여주는 부분.
- **scenes.py** — 자체 제작 데이터. 전주사고·전라감영·경기전 등 역사 장면 정보.
- **narrator.py** — AI 내레이션 생성기. 장면 데이터로 프롬프트를 만들어 로컬 AI를 호출.
- **requirements.txt** — 설치할 파이썬 도구 목록 (streamlit, ollama).
