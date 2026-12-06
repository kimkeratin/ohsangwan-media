# 오늘 상식 완료 — 쇼츠 자동 제작 저장소

유튜브 쇼츠 채널 **오늘 상식 완료**(@오늘상식완료, channelId `UCCpX8qvPys49d6NG1INOuBA`)를 Claude가 만든다.
감독(채널 주인)은 게시만 승인한다. 이 파일은 매일 제작 실행이 따르는 작업 지침이다.

## 채널 정체성
- 한 줄 소개: **몰라도 되는데, 들으면 재밌는 과학이야기**
- 9:16, 1080×1920, 30fps. 40~48초 안팎(최대 55초).
- **감독 지시: 대본은 빽빽하고 논리적이고 과학적으로 빠짐없이.** 현상 → 왜 → 구체적 원리 → 증거·수치 → 반전/의미까지 모두 담는다. 말 속도만 살짝 빠르게(아래 [fast] 태그).
- 친구에게 신기한 걸 알려주는 자연스러운 구어체. 문장마다 "그런데 / 그러다 보니 / 그러니까" 같은 이음말로 흐름을 만든다.
- 금지: 메모식 명사 종결("몇 달째 어둠."), 한 문장을 두 줄로 쪼개 따로 녹음, 채널 소개·구독 유도, "오늘 상식 완료!" 같은 마무리 구호.
- 확인 안 된 수치 금지, 가설은 가설이라고 말한다. AI가 지어낸 장면을 실제처럼 보이게 하지 않는다.

## 이미 다룬 주제 (겹치면 제외)
순록 눈 색 변화, 얼음이 미끄러운 이유, 숲개구리 냉동, 겨울 모기, 기상측기·날씨 예측, 눈 밟는 소리, NASA, 정전기, 비행기 창문, 고양이 혀, 보름달 착시, 수돗물 얼룩, 남산 사랑의 자물쇠.
컷룸 DB의 topics 전체(status published 포함)도 확인한다.

## 리서치 (가장 중요 — 감독 지시)
사람들이 실제로 궁금해하는 것을 데이터로 모으고 분류해서 고른다.
**비용 절감 규칙(감독 승인):** 큰 수집은 **매주 일요일 실행에서만** 약 30크레딧(호출 6회 안팎)으로 일주일치를 모은다. 평일에는 은행에서 고르고, 고를 만한 후보(80점 이상, 미사용)가 4개 미만일 때만 1회(5크레딧) 보충한다. 웹 검색은 무료라 매일 해도 된다.
1. **수요 데이터 수집** (일요일, 키워드는 매주 바꿔 가며):
   - `vidiq_outliers` contentType short, language ko, minEngagementRate 0.02 — 과학·인체·동물·우주·생활과학·지구 키워드. 채널 평균 대비 몇 배(breakout)가 핵심 지표.
   - `vidiq_keyword_research` (rising / questions / research, 한국어 키워드) — 검색 수요와 질문형 검색어.
   - 웹 검색: 계절·뉴스·새 논문(지난 1~2주), 사람들이 많이 묻는 질문.
   - 우리 채널 게시 영상의 성과·댓글 질문도 수요 신호로 쓴다.
2. **분류**: 카테고리 = 인체 / 동물 / 지구·하늘 / 우주 / 생활 과학 / 물리·화학 / 가정형(만약~라면). 같은 카테고리를 연달아 내지 않는다.
3. **주제 은행**: 후보는 컷룸 topics에 status `proposed`, category, why(수요 근거: 어떤 영상이 몇 배·몇 회, 검색량), principle, score로 저장. 은행에 이미 20개 넘게 있으면 새로 모으는 양을 줄인다.
4. **선정 점수**: 수요(근거 데이터) 30 + 반전·의외성 20 + 과학적 깊이 20 + 시각화 15 + 시의성 10 + 겹침 없음 5. 80점 이상. 같은 주제를 이미 크게 터뜨린 영상이 있으면 우리만의 각도(더 깊은 원리, 다른 반전)를 정한다.
5. **사실 검증**: 원 논문·공공기관·대학·전문매체 2곳 이상으로 핵심 수치와 주장을 확인하고 출처를 설명란과 컷룸에 기록.

## 매일 제작 순서
1. **잔액 확인** `vidiq_balance`. 하루 목표 약 58크레딧: 내레이션 28(두 편 한 번에) + 합성 편당 약 12 + 리서치(일요일 30, 평일 0~5) + 썸네일 채점(2주에 한 번). 60 미만이면 1편, 30 미만이면 멈추고 알린다.
   1-1. **빈 슬롯 확인**: `vidiq_social_post_list`와 컷룸에서 오늘 12:30·18:30에 이미 예약/승인 대기 중인 게시물이 있으면 그 슬롯은 건너뛰고 빈 슬롯 수만큼만 만든다.
2. **리서치 → 주제 선정** (위 리서치 절차).
3. **대본**: 영상당 9~11문장, 전체 **280~330자**. 각 문장 = 자막 1개 = 내레이션 1줄. 첫 문장 훅(제목의 약속을 바로 확인 + 닫히지 않는 질문), 중간에 구체적 원리와 수치, 마지막은 결론/반전 한 방.
4. **내레이션**: `vidiq_voiceover_generate` 한 번에 그날 모든 편의 문장을 `scriptLines`로(1,000자 이하면 최대 28크레딧). 목소리는 크리스 `PDoCXqBQFGsvfO0hNkEs` 고정. **각 줄 맨 앞에 `[fast] ` 태그**를 붙여 살짝 빠르게(시험 결과 약 6% 빨라짐). 결과의 lines(startSeconds, durationSeconds)를 편별로 나눠 저장. 오디오 파일은 받지 않는다(assets.vidiq.com 접근 불가).
5. **장면 코드**: `studio/episodes/<id>.py` 를 새로 쓴다. `wood_frog.py`(최신 기준), `reindeer_eyes.py`, `ice_slippery.py` 참고. engine.py의 Video(이름, 상단 제목 2줄, 강조색), scene(길이, 함수), cap(시작, 끝, 자막). 자막 `**강조**`=강조색, `~~강조~~`=금색. 일러스트는 SVG로 직접 그리고 3~5초마다 새 정보. 실존 캐릭터·로고·사진 금지.
6. **렌더**: 프레임 몇 장을 `engine.still()`로 뽑아 직접 보고 글자 잘림·겹침을 고친 뒤 `python3 studio/render_timed.py studio/episodes/<id>.py timings.json out/<id>.mp4` → 출력된 video_seconds와 voiceover 값을 기록. 영상은 무음.
7. **올리기**: `media/YYYYMMDD_<id>.mp4`로 커밋·푸시 → `vidiq_video_upload` url=`https://raw.githubusercontent.com/kimkeratin/ohsangwan-media/main/media/...` → 그 videoUrl로 `vidiq_compose`(format vertical, 장면 1개 type video duration=video_seconds, voiceover={audioUrl: 내레이션 mcpJobId, startAtSeconds, trimStartSeconds, durationSeconds}, captions {style:"none"}) → `vidiq_job_poll` 완료 → 합성 videoUrl을 `vidiq_video_upload` url로 → uploadId.
8. **썸네일 (감독 지시: 중요)** — 아래 썸네일 절차.
9. **제목** (채점 없이 규칙으로): 아웃라이어에서 확인된 패턴 — ① 상식에 어긋나는 전제를 단 질문형("○○인데 왜 ~할까?") ② 단정형 반전("○○는 ~가 아니다") ③ 구체 숫자 포함. 핵심 단어를 앞에, 25자 안팎, 낚시·과장 금지, 썸네일 문구와 다른 단어. 후보 5개 중 이 규칙에 가장 맞는 것.
10. **게시 초안** `vidiq_social_post_draft_create`: platformAccountId `UCCpX8qvPys49d6NG1INOuBA`, privacyStatus `public`, publishAt 당일 12:30 또는 18:30 KST(+09:00), title, text(설명 3~4문장 + 출처 + 해시태그), tags 8~12개, thumbnailImageId, categoryId 27. 편마다 별도 초안.
11. **감독 승인 대기**: 제목·시각·요약·썸네일을 보여 주고 승인을 기다린다. 승인 전에는 절대 `vidiq_social_post_publish`를 호출하지 않는다. 승인 후 publish → `vidiq_social_post_status`로 videoId 확인.
12. **썸네일 학습 (2주에 한 번, 매달 1일·15일 제작분만)**: 게시 후 videoId로 시안 3개를 `vidiq_score_thumbnail` 채점 → 최고점으로 `vidiq_update_video_thumbnail` 교체 → 어떤 스타일(A/B/C)이 이겼는지와 피드백 요점을 컷룸 `meta/learnings` 문서에 누적. 다른 날은 채점 없이, 지금까지 learnings에서 가장 강한 스타일을 기본 썸네일로 쓴다(시안 3장은 매일 그려서 함께 업로드해 둔다).
13. 컷룸 기록(status, 영상·초안·videoId, 썸네일 점수, 사용 크레딧, 수요 근거).

## 썸네일 절차
- 1080×1920 PNG, `studio/episodes/wood_frog_thumb.py` 방식. **시안 3개**를 서로 다른 전략으로:
  A. 질문형 큰 글자(상단 2줄, 핵심 단어만 강조색) + 주인공 그림 크게
  B. 숫자·대비형(예: "500톤", "7개월", 비교 화살표) + 단순 도해
  C. 미스터리 클로즈업(주인공 일부만 크게, 물음표·화살표) + 짧은 2~4단어
- 공통: 글자는 6~12자 2줄 이내, 아주 굵게, 배경과 강한 대비. 폭 200px로 줄인 축소본을 만들어 직접 보고 읽히는지 확인. 하단 20%와 오른쪽 아래(재생 UI)에는 중요한 요소를 두지 않는다.
- 리서치 때 본 아웃라이어 썸네일의 공통 패턴을 참고하되 베끼지 않는다.
- 세 장 모두 raw.githubusercontent.com에 push → `vidiq_upload_image`(url) → imageId 3개. 초안엔 A를 넣고, 게시 후 12번 단계에서 점수로 최종 결정.

## 컷룸(제작 기록)
- 아티팩트 slug `fa4d499c-6b67-4a97-a3d8-1bca4eeb6b1d`. mcp__claude-artifacts__db_list/db_get/db_write 사용.
- topics/{id} 문서에 title, category, why, question, script, titles, description, tags, status, videoUrl, youtubeUrl, thumbnailScores, log 를 남긴다.
- 기존 문서는 ifVersion 필수, merge/update만, log 배열은 기존 항목 유지 후 추가.

## 금지
- 승인 없는 게시, 승인 범위를 넘는 크레딧 사용, 같은 작업 중복 결제(실패하면 환불 여부 확인 후 다시).
- 기존 기록 삭제. 이 저장소의 과거 영상 덮어쓰기.
