# 커넥터 연결

Linkroom Muse 번역 API는 미니PC `g3s`에서 돌아가고, Tailscale 네트워크 안에서만 닿아요. Funnel은 켜지 않아요.

## 토큰

토큰은 이 문서에도, 코드에도, 채팅에도 적지 않아요. **새 환경에서 직접 입력**해요.

새 Muse에서 커넥터를 연결할 때 아래 정보로 보안 연결을 만들고, 토큰은 그 화면에서 직접 입력하세요.

```json
{
  "provider": "linkroom-muse",
  "auth_scheme": "api_key",
  "placement": "bearer_header",
  "api_hosts": ["g3s.tail90538e.ts.net"]
}
```

연결이 끝나면 도우미 코드가 등록된 연결에서 자격을 받아 써요. 실제 토큰 값은 코드에 들어가지 않아요.

## Tailscale

새 Muse 기기는 Tailscale 네트워크에 승인받아야 미니PC에 닿아요. 승인 링크를 열어 직접 승인하세요.

Tailscale 정책은 [vascoihwa/toolkit](https://github.com/vascoihwa/toolkit)의 `tailscale/`를 보세요.

## 연결 확인

처음에는 읽기만 하는 큐 조회로 확인해요.

```text
python3 linkroom_muse.py queue
```

처음 연결할 때는 승인 카드가 뜰 수 있어요. 직접 승인해 주세요.

응답에는 `recipe`(`ko-muse-v1`), `instructions`(번역 규칙 원본), `answer_format`, `units`가 들어 있어요. `units`가 비어 있으면 번역할 게 없는 거예요.

## 결과 보내기

```text
python3 linkroom_muse.py results /tmp/muse_results.json
```

본문 형식은 아래와 같아요.

```json
{"recipe":"ko-muse-v1","results":[{"unit_key":"…","translations":[{"id":"0","text":"<s0>…</s0>"}]}],"usage":{"input_tokens":0,"output_tokens":0}}
```

응답에는 받아들여진 유닛과, 거절된 유닛의 `code`가 들어 있어요. 거절 대응은 `docs/rejections.md`를 보세요.

## 오류가 나면

- 401이나 403이 나오면 먼저 요청을 확인하세요. 도우미가 자격을 붙였는지, 호스트가 등록돼 있는지, 인증 방식이 맞는지 봐요.
- 자격을 붙인 요청도 계속 거절될 때만, 위 정보로 다시 연결하세요.
- 실패하거나 시간 초과된 뒤에는, 다시 보내기 전에 큐를 읽어서 현재 상태를 확인하세요. 첫 요청이 이미 완료됐을 수 있어요.

## 서버 쪽 안내

서버 쪽 안내는 [vascoihwa/linkroom](https://github.com/vascoihwa/linkroom)의 `selfhost/docs/feed-muse/REBUILD.md`를 보세요.
