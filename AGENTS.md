# AGENTS.md

> **2026-12-16 옮김 — 이 저장소는 더 고치지 않아요.** 내용은 커밋 기록째 [`vascoihwa/muse-lab`](https://github.com/vascoihwa/muse-lab)의 `linkroom/translate/` 폴더로 옮겼어요(비공개). 새 수정은 거기에 올려요. 설치된 스킬 폴더 이름(`linkroom-muse-translation`)과 커넥터 이름(`custom.linkroom-muse`)은 그대로예요. Muse가 옮겨 간 것을 확인하면 이 저장소는 보관(읽기 전용)으로 바꿔요.

이 구성의 이름은 Muse 릴레이 번역이고, 쓰인 방식은 에이전트 릴레이(vascoihwa/toolkit의 patterns/agent-relay.md)다.

이 저장소를 읽는 AI가 Linkroom Muse 번역을 스스로 다시 세울 수 있게 적은 안내예요.

자세한 공통 규칙은 [vascoihwa/toolkit](https://github.com/vascoihwa/toolkit)의 `AGENTS.md`를 따르세요.

## 읽는 순서

1. `README.md` — 이 저장소가 무엇인지, 새 Muse에서 스킬을 넣는 순서, 사람이 직접 해야 하는 것
2. `skill/SKILL.md` — 번역 작업 순서와 거절 대응. 번역 규칙 원본은 서버의 큐 응답 `instructions`예요.
3. `docs/` — `connector.md`(연결), `schedule.md`(10분 정기 작업), `rejections.md`(거절 코드 대응)

서버 쪽 안내는 [vascoihwa/linkroom](https://github.com/vascoihwa/linkroom)의 `selfhost/docs/feed-muse/REBUILD.md`, Tailscale 정책은 [vascoihwa/toolkit](https://github.com/vascoihwa/toolkit)의 `tailscale/`를 보세요.

## AI 혼자 할 일

- **스킬 넣기**: `skill/` 폴더(`SKILL.md`, `linkroom_muse.py`)를 새 Muse의 `~/workspace/custom-skills/linkroom-muse-translation/`에 넣어요.
- **10분 정기 작업 만들기**: `docs/schedule.md`대로 정기 작업을 만들어요. 빈 큐면 조용히 끝내고, 성공하면 알리지 않아요.
- **큐 확인**: 연결 뒤 큐를 한 번 가져와서 되는지 확인해요.

  ```text
  python3 linkroom_muse.py queue
  ```

## 사람이 할 일

아래는 AI가 대신할 수 없어요. 사람에게 요청하세요.

- **토큰 입력**: 미니PC 번역 API 토큰을 새 환경의 보안 연결에 직접 입력해요.
- **Tailscale 승인**: 새 Muse 기기를 Tailscale 네트워크에 승인해요. Funnel은 켜지 않아요.
- **처음 승인 카드**: 처음 큐를 가져올 때 뜨는 승인 카드를 직접 승인해요.

## 금지

- 토큰·비밀번호·비밀값을 출력하거나, 파일·채팅·로그·저장소에 저장하지 마세요.
- 번역 작업 중에 GitHub에 업로드하지 마세요. 번역 결과는 서버 API로만 보내요.
- 원문에 없는 말을 붙이지 마세요. 이름만 나열된 부분은 건너뛰지 말고 원문 그대로 보내고, 문장이 있는 부분만 번역해요.
- 숫자를 피하려고 뜻을 바꾸지 마세요. 예: "secondary offering"은 "구주 매출"이에요.
- 기존에 받아들여진 번역을 다시 번역하거나, 실패했을 때 다른 모델로 자동 전환하지 마세요. 실패한 항목은 대기 상태로 둬요.
