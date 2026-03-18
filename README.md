# Cursor Cloud Agents API Example

[Cursor Cloud Agents API](https://cursor.com/docs/cloud-agent/api/endpoints) 를 Python CLI로 간단하게 사용하는 예제입니다.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# .env 파일을 열어 CURSOR_API_KEY 와 GITHUB_REPO 를 입력하세요.
```

API Key는 [Cursor Dashboard](https://cursor.com/settings) 에서 발급받을 수 있습니다.

## Usage

```bash
# API Key 확인
python cursor_agent.py whoami

# 사용 가능한 모델 목록
python cursor_agent.py models

# 에이전트 목록 조회
python cursor_agent.py list

# 새 에이전트 실행 (PR 자동 생성 없이)
python cursor_agent.py launch "Add a README.md with installation guide"

# 새 에이전트 실행 (PR 자동 생성)
python cursor_agent.py launch "Fix typos in docs" --pr

# 특정 브랜치 기준으로 실행
python cursor_agent.py launch "Refactor auth module" --ref develop

# 에이전트 상태 확인
python cursor_agent.py status bc_abc123

# 에이전트 대화 내역 조회
python cursor_agent.py conversation bc_abc123

# 실행 중인 에이전트 중지
python cursor_agent.py stop bc_abc123

# 에이전트 삭제
python cursor_agent.py delete bc_abc123
```
