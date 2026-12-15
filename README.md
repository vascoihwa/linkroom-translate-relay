# Linkroom Muse 번역

> **2026-12-16 옮김 — 이 저장소는 더 고치지 않아요.** 내용은 커밋 기록째 [`vascoihwa/muse-lab`](https://github.com/vascoihwa/muse-lab)의 `linkroom/translate/` 폴더로 옮겼어요(비공개). 새 수정은 거기에 올려요. 설치된 스킬 폴더 이름(`linkroom-muse-translation`)과 커넥터 이름(`custom.linkroom-muse`)은 그대로예요. Muse가 옮겨 간 것을 확인하면 이 저장소는 보관(읽기 전용)으로 바꿔요.

이 구성의 이름은 Muse 릴레이 번역이고, 쓰인 방식은 에이전트 릴레이(vascoihwa/toolkit의 patterns/agent-relay.md)다.

이 저장소는 **Linkroom 투자 정보 피드 번역**을 Muse가 이어서 할 수 있게 만든 스킬과 코드예요.

Linkroom 홈페이지에 모이는 해외 X/Telegram 글을 한국어로 번역해서, 미니PC 서버에 다시 보내는 작업이에요. 번역 규칙 원본은 서버가 주는 큐 응답의 `instructions`이고, 이 저장소에는 순서와 거절 대응만 적어 두었어요.

## 이 저장소가 무엇인지

- `skill/SKILL.md` — 번역 작업 순서와 거절 대응을 적어 둔 스킬 설명서예요.
- `skill/linkroom_muse.py` — 큐를 가져오고 결과를 보내는 도우미 코드예요. 토큰은 이 파일에 없어요.
- `docs/connector.md` — API 연결 방법이에요. 토큰은 새 환경에서 직접 입력해요.
- `docs/schedule.md` — 10분마다 도는 정기 작업 설명이에요.
- `docs/rejections.md` — 거절 코드별 대응 방법이에요.

토큰, 비밀번호, Tailscale 비밀 정보는 이 저장소에 넣지 않아요.

## 새 Muse에서 스킬을 넣는 순서

1. 이 저장소를 받습니다.
2. `skill/` 폴더를 새 Muse의 `~/workspace/custom-skills/linkroom-muse-translation/`에 넣습니다. `SKILL.md`와 `linkroom_muse.py`가 같이 있어야 해요.
3. `docs/connector.md`대로 커넥터를 새로 연결합니다. 토큰은 새 환경에서 직접 입력해요.
4. Tailscale에 새 Muse 기기를 승인해서 미니PC에 닿게 합니다.
5. `docs/schedule.md`대로 10분 정기 작업을 만듭니다.
6. 큐를 한 번 가져와서 연결이 되는지 확인합니다.

## 직접 해야 하는 것

아래는 저장소만으로는 안 돼요. 사람이 직접 해야 해요.

- **토큰 입력**: 미니PC 번역 API 토큰을 새 환경의 보안 연결에 직접 입력해요. 채팅이나 파일에 적지 마세요.
- **Tailscale 승인**: 새 Muse 기기를 Tailscale 네트워크에 승인해요. Funnel은 켜지 않아요.
- **10분 정기 작업**: 스케줄은 새 환경에서 새로 만들어요.
- **처음 승인 카드**: 처음 큐를 가져올 때 승인 카드가 뜰 수 있어요. 직접 승인해 주세요.

## 서버 쪽 안내

- 서버 쪽 안내는 [vascoihwa/linkroom](https://github.com/vascoihwa/linkroom)의 `selfhost/docs/feed-muse/REBUILD.md`를 보세요.
- Tailscale 정책은 [vascoihwa/toolkit](https://github.com/vascoihwa/toolkit)의 `tailscale/`를 보세요.
