# 채사장 패밀리 피드백 관리 (Feedback Management)

채사장 계열 스킬(`chaesajang-style`, `chaesajang-advisor`, `chaesajang-dialogue`, `chaesajang-style-youtube-scripter`, `chaesajang-write-teacher`)의 글쓰기 품질 개선, 문체 교정, 프롬프트 개선을 위한 피드백을 기록하고 관리하는 공간입니다.

---

## 폴더 구조

```
feedback/
├── README.md               # 피드백 현황 대시보드 및 가이드
├── in_progress/            # 접수 및 검토/작업 진행 중인 피드백
└── completed/              # 코어 반영 및 검증이 완료된 피드백
```

---

## 피드백 라이프사이클

1. **접수 및 기록 (in_progress/)**: 전달된 피드백의 원문과 핵심 진단, 개선 아이디어를 기록합니다.
2. **검토 및 코어 반영**: 피드백 내용을 검토하여 `chaesajang-core` (안티패턴, 레퍼런스, 시선 등)에 반영할지 결정하고 작업합니다.
3. **완료 및 아카이빙 (completed/)**: 코어 반영 및 동기화(`sync_core.py`) 검증 완료 후, 피드백 문서를 `completed/` 폴더로 이동하고 히스토리를 갱신합니다.

---

## 피드백 목록

### 🟡 진행 중 (In Progress)

| ID | 제목 | 대상 | 등록일 | 파일 링크 |
|---|---|---|---|---|
| - | (현재 진행 중인 피드백 없음) | - | - | - |

### 🟢 완료 (Completed)

| ID | 제목 | 대상 | 완료일 | 반영 위치 | 파일 링크 |
|---|---|---|---|---|---|
| FB-001 | 좋은 문장 뒤 과잉 해설 및 멈추는 능력 | chaesajang-style | 2026-08-27 | AP-11, 문장 패턴, 시선 원칙 | [FB-001](./completed/FB-001_좋은_문장_뒤_과잉_해설.md) |
| FB-002 | 「SNS 비교와 모방 욕망」 글 종합 리뷰 (-8점) | chaesajang-style | 2026-08-27 | AP-11, 연결·범위·결론 기준 | [FB-002](./completed/FB-002_SNS_비교_글_종합_리뷰.md) |
| FB-003 | 「죽음을 생각하면 왜 삶이 선명해지는가」 글 종합 리뷰 (-6점) | chaesajang-style | 2026-08-27 | AP-11, 범위·결론 기준 | [FB-003](./completed/FB-003_죽음과_유한성_글_종합_리뷰.md) |
| FB-004 | 억지 분야 횡단 (철학자 소환 강제) | chaesajang-style | 2026-12-11 | SKILL.md 완성 점검 3번 | [FB-004](./completed/FB-004_억지_분야_횡단.md) |
| FB-005 | 수렴 선언 반복 | chaesajang-style | 2026-12-11 | SKILL.md 완성 점검 1번 | [FB-005](./completed/FB-005_수렴_선언_반복.md) |
| FB-006 | 뻔한 현대 착지 (휴대폰 진동) | chaesajang-style | 2026-12-11 | SKILL.md 완성 점검 4번 | [FB-006](./completed/FB-006_뻔한_현대_착지.md) |
| FB-007 | advisor·youtube-scripter에 FB-004~006 이식 | advisor, youtube-scripter | 2026-12-11 | mode_write.md 점검 1·3·4번, youtube SKILL.md 점검 2·6번 | [FB-007](./completed/FB-007_advisor_youtube_이식.md) |
| FB-008 | 확신 명제의 결론 상투구화 | core (style, advisor, dialogue, youtube-scripter) | 2026-12-11 | persona_core.md 4절 | [FB-008](./completed/FB-008_확신_명제_상투구.md) |
| FB-009 | dialogue 억지 분야 연결 (기각, 기존 유지) | chaesajang-dialogue | 2026-12-11 | 변경 없음 | [FB-009](./completed/FB-009_dialogue_억지_연결_기각.md) |
| FB-010 | youtube-scripter 7막 뼈대 고정 | core (youtube-scripter) | 2026-12-17 | template_youtube.md 전체 대본 출력 형식 | [FB-010](./completed/FB-010_youtube_7막_고정.md) |
| FB-011 | youtube 현실 연결 상투구 (엘리베이터 소리) | chaesajang-style-youtube-scripter | 2026-12-17 | SKILL.md 완성 점검 6번 | [FB-011](./completed/FB-011_youtube_현실연결_상투구.md) |
| FB-012 | 친구 글 결론 반복 ('그 친구 앞의 나를 잃는다') | chaesajang-style, advisor | 2026-12-18 | SKILL.md 완성 점검 4번, mode_write.md 점검 4번 | [FB-012](./completed/FB-012_친구_결론_반복.md) |
| FB-013 | 자아의 이력과 신념을 본인 발언에 맞추기 | core (style, advisor, dialogue, youtube-scripter) | 2026-12-24 | persona_core.md 2~7·9절 | [FB-013](./completed/FB-013_자아_이력과_신념_교정.md) |
| FB-014 | 설명하는 글의 위트 | core, style, advisor | 2026-12-24 | reference_core.md 위트, 완성 점검 9번 | [FB-014](./completed/FB-014_설명글의_위트.md) |
| FB-015 | 유튜브 답 먼저 말하기 (기각, 기존 유지) | youtube-scripter | 2026-12-24 | 변경 없음 | [FB-015](./completed/FB-015_youtube_답_먼저_기각.md) |
| FB-016 | 글쓰기 선생님 진정성·퇴고 (변경 없음) | write-teacher | 2026-12-24 | 변경 없음 | [FB-016](./completed/FB-016_write-teacher_변경_없음.md) |
| FB-017 | 자막을 근거로 쓰는 절차 | family-optimizer | 2026-12-24 | references/transcript-evidence.md | [FB-017](./completed/FB-017_optimizer_자막_근거_절차.md) |
| FB-018 | 통합 회귀에서 찾은 옮겨 적기 ("안 읽어도 괜찮아") | core (style, advisor, dialogue, youtube-scripter) | 2026-12-24 | persona_core.md 6절 | [FB-018](./completed/FB-018_통합_회귀_옮겨_적기.md) |
| FB-019 | PR #1 비교에서 찾은 문구 정정 (생존의 문제, 절반) | core (style, advisor, dialogue, youtube-scripter), advisor | 2026-12-24 | persona_core.md 4절, advisor SKILL.md | [FB-019](./completed/FB-019_PR1_비교_문구_정정.md) |

---

## 피드백 간 관계

- **FB-001 ↔ FB-002 ↔ FB-003 (공통 패턴)**: 세 피드백 모두 같은 습관의 다른 표현을 진단한다.
  - FB-001: **멈추는 능력** — 좋은 문장 뒤 과잉 해설을 멈추지 못함
  - FB-002: **버리는 능력** — 좋은 문장을 쓰는 능력과 버리는 능력은 별개. 퇴고 기준: "이 문장이 없어지면 독자가 새로운 정보를 잃는가?"
  - FB-003: **아끼는 능력** — 비슷한 결론을 중간에서 소모하면 마지막 타격감이 약해짐. 좋은 문장을 추가하는 능력보다 아끼는 능력이 중요.
- **코어 반영 결과**: 세 피드백은 하나의 안티패턴 AP-11(의미 중복과 과잉 해설)로 통합됐고, 과잉 해설·의미 중복·결론 조기 소모가 그 하위 형태다.
- **FB-004 → FB-005**: FB-004 이후 남은 수렴 선언 반복은 FB-005에서 AP-11(결론 조기 소모)을 완성 점검 1번에 연결해 다뤘다. 점검 항목이 예시 문장을 인용하면 그 문장이 출력에 그대로 옮겨질 수 있다(FB-005 후보 2).
- **FB-006**: 휴대폰 진동식 현대 착지는 완성 점검 4번에서 다뤘다. 원인으로 추정되는 공통 코어 template_core.md의 '확장 후 착지' 예시(휴대폰으로 시작)는 그대로 두었다.
- **관찰 중**: 친구 글에서 우주 팽창 비유가 2회 연속 등장했다(FB-005 후보 3, FB-006). 반복되면 별도 후보로 다룰 것. FB-012의 22편에는 없었다.
- **FB-007**: style 점검을 고칠 때는 advisor mode_write.md(정본 동기화 대상)와 youtube-scripter 점검도 함께 확인한다. dialogue는 시선 블록을 쓰지 않고 실질 앵커 규칙이 있어 같은 증상이 없었다.
- **FB-008**: "세계는 나에게 드러난 세계다"류 결론은 persona_core.md 4절에서 다뤘다(명제 문장 3/5 → 0/10).
- **FB-010**: youtube 출력 형식이 일곱 막 이름을 고정해 SKILL.md의 "순서가 아니라 방향"을 이겼다. 막 이름을 전개 구조에서 정하게 하자 표준 막 이름 6/6 → 0/6, '현실 연결' 전용 막 6/6 → 0/6. 26단의 상투 착지는 2/2 → 1/2로 남았다. 출력 형식의 빈칸 이름은 산문 지침보다 강하게 옮겨진다. 형식을 고칠 때는 이 점을 먼저 본다.
- **FB-011**: youtube 점검 6번에 style 4번의 출구(오늘 착지는 선택, 재료가 없으면 원문 장면 안에서 끝냄)를 되살리고 '같은 감정의 다른 대본에 옮겨 보기' 시험을 붙였다. 블라인드 판정으로 상투 착지 3/6 → 0/6, 오늘이 곧 재료인 주제(시간)의 연결은 유지. 금지 소재 목록은 쓰지 않았다(휴대폰 → 엘리베이터처럼 옮겨 갈 뿐이다). 대가로 고전 원문 대본은 대부분(5/6) 시청자 생활로 돌아오지 않는다.
- **FB-012**: FB-008 뒤에도 남은 친구 글의 '그 시절의 나를 잃는다' 결론을 다뤘다. style 점검 4번에 '같은 주제의 다른 글 끝에 옮겨 보기' 시험을 붙였다. FB-011과 같은 형태이고 금지 문구는 쓰지 않았다. advisor mode_write.md 4번에도 같은 시험을 넣었다. 블라인드 판정 결과는 다음과 같다(친구·옛집 9편씩).
  - 모티프: 2/9 → 0/9
  - 옮겨 보기 S: 6/9 → 0/9
  - '억지': 0 → 0
  - 인플레이션 수렴: 유지
  직접 판독으로는 S가 6~7/9 → 3~5/9로, 줄어든 폭이 블라인드 판정보다 작다. advisor에서는 결론 명제('친구가 아니라 함께 있던 세계를 잃었다')가 2/2로 그대로였다.
- **FB-013 → FB-018**: FB-013~017을 합친 실행에서, FB-013이 persona_core 6절에 넣은 조언 문장이 대화 첫머리에 그대로 옮겨졌다(5/5 → 0/3). 본인이 실제로 한 말이라도 규칙으로 적으면 상투구가 된다. 합친 결과는 따로 실행해 본다.
- **FB-013 → FB-019**: FB-013이 코어 2절을 고칠 때, 그 절을 근거로 드는 advisor SKILL.md의 문장을 놓쳤다. 코어를 고치면 그 절을 가리키는 문장도 찾아본다.
- **후속 과제**: 친구 글의 '그 친구 앞의 나를 잃는다' 결론은 FB-012에서 다뤘다(style 친구 0/4). 친구 글의 인연·씨앗 착지가 기준·후보 모두 2/4로 남았다(FB-008 수정 후 출력에도 있었다). 옮겨 보기 시험은 실행마다 같은 틀이 되풀이되는 것은 잡지 못한다. 반복되면 별도 후보로 다룬다. dialogue 26단 2회차에 칸트가 등장했으나, FB-009 비교에서 기준 빈도가 1/5로 낮아 점검 추가는 기각했다(실사용에서 반복되면 표본을 늘려 재검토). youtube 현실 연결의 엘리베이터 소리(누적 4회)는 FB-011에서 다뤘다(16편 중 0회).
