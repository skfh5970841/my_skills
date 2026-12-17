# my_skills

채사장 계열 글쓰기 스킬과 그 개선 기록을 모아 둔 저장소다.

## 스킬

스킬은 모두 [`chaesajang-family-v2/`](chaesajang-family-v2/README.md)에 있다.

| 스킬 | 하는 일 |
|---|---|
| `chaesajang-style` | 채사장 스타일의 완성 산문 (새로 쓰기·기존 글 변환) |
| `chaesajang-advisor` | 주제 자문과 개요, 거기서 이어지는 집필 |
| `chaesajang-dialogue` | 채사장과 대화하듯 주제를 함께 생각하기 |
| `chaesajang-style-youtube-scripter` | 교양형 유튜브 대본 |
| `chaesajang-write-teacher` | 사용자가 직접 쓰도록 돕는 훈련·첨삭 |
| `chaesajang-family-optimizer` | 위 스킬들을 작게 고치고 전후를 비교해 개선 |

공통 내용(자아, 함정, 문장 패턴 등)은 `chaesajang-core/` 한 곳에서 고치고 `sync_core.py`로 각 스킬에 배포한다. 스킬 폴더 안의 `*_core.md`는 사본이므로 직접 고치지 않는다.

## 자주 쓰는 명령

`chaesajang-family-v2/`에서 실행한다.

```bash
python3 sync_core.py           # 코어를 각 스킬에 반영하고 skills/·dist/를 다시 만든다
python3 sync_core.py --check   # 0이면 동기화됨, 2면 드리프트 (새로 클론한 직후에는 dist/가 없어 2가 정상)
python3 -m pytest -q           # 레지스트리·동기화·참조 무결성·optimizer 테스트
```

설치용 패키지는 `sync_core.py` 실행 후 `dist/packages/<스킬>.skill`에 생긴다.

## 그 밖의 폴더

| 폴더 | 내용 |
|---|---|
| `chaesajang-family-v2/feedback/` | 스킬 출력에 대한 피드백과 전후 비교 기록 (FB-001~) |
| `chaesajang-family-v2/evals/` | 평가 사례 |
| `origin/` | 문체 분석의 원자료와 분석 결과. 저작물 전문은 `.gitignore`로 제외 |
| `docs/` | 개선 계획과 설계 문서 |
| `prompts/` | 스킬 밖에서 쓰는 단독 프롬프트 (Threads 에이전트, 이미지 프롬프트, Deep Research 프롬프트) |
