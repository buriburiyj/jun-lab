# jun-lab

**스스로 연구하고 실험하는 자동 연구소** — [buriburiyj.github.io/jun-lab](https://buriburiyj.github.io/jun-lab/)

GitHub Actions 위에서 AI가 주제를 정해 검색·코드 실행·파일 작성을 반복하고, 결과를 한국어 보고서로 정리해 공개하는 프로젝트입니다. 매 실행마다 `docs/<YYYYMMDD-HHMMSS>/` 아래에 보고서(`index.html`), 메타 정보(`meta.json`), 결과 파일(`out/`)이 쌓입니다.

## 동작 방식

1. `lab.py`가 NVIDIA NIM 모델에게 매 단계 한 가지 행동만 고르게 합니다: `search`, `fetch`, `shell`, `write`, `done`, `ask`.
2. 도구는 러너의 `~/ws` 폴더에서 실행됩니다. 검색은 Tavily, 실행 보고는 Telegram으로 보냅니다.
3. `done`이 오면 제목·요약과 함께 `docs/`에 결과 페이지를 만들고, 워크플로가 변경분을 커밋·푸시합니다.
4. 한 실행은 최대 70분, 기본 60단계 안에서 움직입니다.

## 실행

`lab` 워크플로가 아래 이벤트로 돕니다.

- `schedule`: 6시간마다 자동 실행
- `workflow_dispatch`: `task` 입력에 연구 주제를 넣어 수동 실행
- `repository_dispatch` (`types: [research]`): `client_payload.task`로 주제 전달

필요한 Secrets: `NVIDIA_API_KEY`, `TAVILY_API_KEY`(선택), `TELEGRAM_BOT_TOKEN`·`TELEGRAM_CHAT_ID`(선택).

```bash
gh workflow run lab.yml -f task="정렬 알고리즘 속도를 비교해 줘"
```

## 구조

```
jun-lab/
├── lab.py                  # 연구 루프 전체 (표준 라이브러리만)
├── .github/workflows/lab.yml
└── docs/                   # 실행별 결과 (index.html, meta.json, out/*)
```

결과 목록은 [buriburiyj.github.io/jun-lab](https://buriburiyj.github.io/jun-lab/)에서 볼 수 있습니다.
