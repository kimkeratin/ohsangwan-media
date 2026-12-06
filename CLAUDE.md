# 오늘 상식 완료 — 쇼츠 자동 제작 저장소

유튜브 쇼츠 채널 **오늘 상식 완료**(@오늘상식완료, channelId `UCCpX8qvPys49d6NG1INOuBA`)를 Claude가 만든다.
감독(채널 주인)은 주제와 게시만 승인한다. 이 파일은 매일 제작 실행이 따르는 작업 지침이다.

## 채널 정체성
- 한 줄 소개: **몰라도 되는데, 들으면 재밌는 과학이야기**
- 9:16, 1080×1920, 30fps. **30~38초 목표(최대 40초).** 감독 요청으로 짧고 빠르게.
- 친구에게 신기한 걸 알려주는 자연스러운 구어체. 문장마다 "그런데 / 그러다 보니 / 그러니까" 같은 이음말로 흐름을 만든다.
- 금지: 메모식 명사 종결("몇 달째 어둠."), 한 문장을 두 줄로 쪼개 따로 녹음, 채널 소개·구독 유도, "오늘 상식 완료!" 같은 마무리 구호(감독이 뺐다).
- 확인 안 된 수치 금지, 가설은 가설이라고 말한다. AI가 지어낸 장면을 실제처럼 보이게 하지 않는다.

## 이미 다룬 주제 (겹치면 제외)
순록 눈 색 변화, 얼음이 미끄러운 이유, 겨울 모기, 기상측기·날씨 예측, 눈 밟는 소리, NASA, 정전기, 비행기 창문, 고양이 혀, 보름달 착시, 수돗물 얼룩, 남산 사랑의 자물쇠.
컷룸 DB의 topics 전체도 확인한다.

## 컷룸(제작 기록)
- 아티팩트 slug `fa4d499c-6b67-4a97-a3d8-1bca4eeb6b1d`. mcp__claude-artifacts__db_list/db_get/db_write 사용.
- topics/{id} 문서에 title, question, script, titles, description, tags, status, videoUrl, youtubeUrl, log 를 남긴다.
- 기존 문서는 ifVersion 필수, merge/update만, log 배열은 기존 항목 유지 후 추가.

## 매일 제작 순서
1. **잔액 확인** `vidiq_balance`. 두 편에 약 52크레딧(내레이션 1회 최대 28 + 합성 편당 약 12). 60 이상이면 2편, 30~59면 1편(12:30 슬롯), 30 미만이면 제작하지 않고 감독에게 알린다.
1-1. **빈 슬롯 확인**: `vidiq_social_post_list`와 컷룸에서 오늘 12:30·18:30에 이미 예약되었거나 승인 대기 중인 게시물이 있으면 그 슬롯은 건너뛰고, 빈 슬롯 수만큼만 만든다(둘 다 차 있으면 제작하지 않는다).
2. **주제 2개** 선정: 웹 검색으로 원 논문·공공기관·전문매체 근거 확인. 점수(호기심25 반전20 시각15 깊이15 공유10 시의성10 제작5) 80점 이상만.
3. **대본**: 영상당 7~8문장, 전체 **190~215자**(크리스 목소리 기준 약 1초에 6.5~7자). 문장당 22~30자, 군더더기 수식어 삭제. 각 문장 = 자막 1개 = 내레이션 1줄. 첫 문장은 훅(제목의 약속을 바로 확인 + 닫히지 않는 질문). 마지막 문장은 결론/반전 한 방.
4. **내레이션**: `vidiq_voiceover_generate` 한 번에 두 편의 문장을 모두 `scriptLines`로 보낸다(1,000자 이하라 최대 28크레딧). 목소리는 크리스 `PDoCXqBQFGsvfO0hNkEs` 고정. 결과의 lines(startSeconds, durationSeconds)를 편별로 나눠 저장. 오디오 파일은 받지 않는다(이 환경에서 assets.vidiq.com 접근 불가).
5. **장면 코드**: `studio/episodes/<id>.py` 를 새로 쓴다. `reindeer_eyes.py`, `ice_slippery.py` 가 기준 예시. engine.py의 Video(이름, 상단 제목 2줄, 강조색), scene(길이, 함수), cap(시작, 끝, 자막) 사용. 자막 `**강조**`=강조색, `~~강조~~`=금색. 장면 일러스트는 SVG로 직접 그리고, 3~5초마다 새 정보. 실존 캐릭터·로고·사진 금지.
6. **렌더**: `python3 studio/render_timed.py studio/episodes/<id>.py timings.json out/<id>.mp4` → 출력된 voiceover 값 기록. 렌더 전 핵심 프레임 몇 장을 `engine.still()`로 뽑아 직접 보고 글자 잘림·겹침을 고친다. 영상은 무음이다.
7. **올리기**: `out/<id>.mp4`를 이 저장소 `media/YYYYMMDD_<id>.mp4`로 커밋·푸시 → `vidiq_video_upload` url=`https://raw.githubusercontent.com/kimkeratin/ohsangwan-media/main/media/...` → 받은 videoUrl로 `vidiq_compose`(format vertical, 장면 1개 type video duration=video_seconds, voiceover={audioUrl: 내레이션 mcpJobId, startAtSeconds, trimStartSeconds, durationSeconds}, captions {style:"none"}) → `vidiq_job_poll` 완료 → 합성 videoUrl을 다시 `vidiq_video_upload` url로 → uploadId.
8. **썸네일**: `studio/thumbs_example.py`처럼 1080×1920 PNG. 썸네일 문구는 제목과 다른 단어. `vidiq_upload_image`는 공개 URL로(raw.githubusercontent.com에 push한 PNG).
9. **게시 초안** `vidiq_social_post_draft_create`: platformAccountId `UCCpX8qvPys49d6NG1INOuBA`, privacyStatus `public`, publishAt 첫 편 당일 12:30 KST(+09:00), 둘째 편 당일 18:30 KST, title, text(설명+출처+해시태그), tags, thumbnailImageId. 두 편은 각각 별도 초안.
10. **감독 승인 대기**: 두 초안의 제목·게시 시각·설명 요약을 보여 주고 "승인"을 기다린다. 승인 전에는 절대 `vidiq_social_post_publish`를 호출하지 않는다. 감독이 이 세션에서 "승인"하면 그때 두 초안을 publish 한다.
11. 컷룸에 기록(status script_review→video_review→publish_ready, 영상·초안 id, 사용 크레딧).

## 금지
- 승인 없는 게시, 승인 범위를 넘는 크레딧 사용, 같은 작업 중복 결제(실패하면 환불 여부 확인 후 다시).
- 기존 기록 삭제. 이 저장소의 과거 영상 덮어쓰기.
