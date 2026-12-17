# AI 글쓰기 패턴 카탈로그

출처: Wikipedia talk:Signs of AI writing (2026년 11~12월 토론). 강도는 강/중/약으로 표시한다. [scan]은 scripts/scan.py가 잡는 항목이다.

## 목차
- A. 낚시·가짜 통찰 문구
- B. 마크업·서식 이상
- C. Claude 특유 문체
- D. ChatGPT 계열 억지 수동태
- E. 편집 요약
- F. 문장부호
- G. 토론·댓글 답변 공식
- H. 사용자명
- I. 시기별 상투어 (2023 등)
- J. 신호로 쓰면 안 되는 것

---

## A. 낚시·가짜 통찰 문구 [scan] (중)
뜸을 들여서 뻔한 내용을 대단한 것처럼 포장한다. 위키 본문보다 영상 대본, 블로그, 댓글에 많다.
- A1 콜론으로 터뜨리기 (S-07): "Here's the crazy part:", "Here's the best part:"
- A2 가짜 통찰 (S-08): "This is the part (that) nobody tells you", "the part they don't tell you about", "something nobody expected"
- A3 "This is where it gets interesting" (S-09)
- A4 "The useful part is" (S-10), "that is useful context", "the important distinction"
- A5 "Here's the thing" (P-11), "The truth is" (P-12)
- A6 짧은 단정문으로 끊기: "No one asked.", "Something odd happens. No one pays attention."

## B. 마크업·서식 이상 (위키 소스)
- B1 [scan] 위키 문법 안에 마크다운 굵게 `**word**` (강)
- B2 [scan] 사용자 박스나 본문에 이모지 ✈️🩺 (중)
- B3 둥근 모서리, 아무 색이나 칠한 표와 박스 (WP:CANUP). `border-radius`, 임의의 `background:` (중)
- B4 쓸모없는 표: 행마다 열 값이 똑같음 (예: 지구 이름 = 수도 이름) (중)
- B5 `thumb` 파라미터가 빠진 이미지 (약)
- B6 [scan] AI가 쓴 HTML 주석: `<!-- Main Filipino Greeting (Extra Large) -->` (WP:COLLABCOMM) (중)
- B7 본문에 사용자에게 하는 안내문이 남음 ("이 인물은 아직 저명성 기준을 충족하지 않을 수 있습니다") (강)
- B8 문서가 자기 자신(같은 위키 문서)을 출처로 인용 (강)
- B9 소스에서 약 70자마다 강제 줄바꿈 (약; VisualEditor 붙여넣기 버그일 수도 있음)
- B10 하이픈 복합 형용사. "well-known"은 신호가 아니고, "wallaby-statistics section"처럼 생소한 조합만 신호다 (약)

## C. Claude 특유 문체 (중~강, 주로 댓글, 설명문, 소프트웨어 문서)
- C1 **무생물 주어 (agentification)**: 개념이나 사물이 행위자가 된다.
  - "A trigger holds only when its condition truly holds"
  - "File count, task size, or a model price ratio never decide the route on their own"
  - "Most of the biography now rests on the NDB entry"
  - "The variable carries the information" (사람이라면 "the information is in the variable")
  - [scan] 자주 쓰는 동사: hold, carry, remember, rest on, decide, own
  - 주의: 능동태 자체가 문제가 아니다. Claude는 수동태로도 이상하게 쓴다 ("A registration moved aside for a category that then could not be removed is put back").
- C2 **극단적 압축 / crash blossom**: 관사와 접속사를 빼서 한 번에 안 읽힌다. "The skill registry catalogs project and installed skills", "the verb carries no negotiated contract row"
- C3 **영화 쿨가이 말투**: 짧고 멋부린 과정 설명에 "하지 않는 것"까지 붙인다.
  - "Nothing is saved unless the editor approves that specific edit."
  - "If the page has changed since review, the edit is skipped."
  - "a 30-day run, one verified fact a day, sources attached, nothing retracted."
  - [scan] "Nothing is X unless", "nothing retracted", "never destroyed"
- C4 **확인 보고 구조**: "I checked X; where I could not verify, I removed it" (AfC 공개문에 Claude 출력을 붙여넣은 사례)
- 참고: Claude가 쓴 문서 본문(예: Opus 4.6 기사)은 무난한 편이다. 이 신호는 본문보다 메타 텍스트에서 찾아라.

## D. ChatGPT 계열 억지 수동태 (AICONNECT) [scan] (중)
- "According to the information available, [name] has been associated with national service and public service activities"
- 주체를 흐리는 "has been associated with", "is known for his involvement in"
- C(Claude)와 반대 방향으로 쏠린다. 모델마다 쏠리는 방향이 다르다는 걸 기억해라.

## E. 편집 요약 [scan]
- E1 50단어 안팎의 장문 요약 (중)
- E2 "Expanded and [x]ed article", "Major expansion:", "Added sourced [x]" (중; 2026년식)
- E3 "Edited for clarity and flow" (중; 2025년식)
- E4 대문자로 시작하고 마침표로 끝나는 완결 문장형 요약 (약)
- 반대 근거: "Deleted", "Modified"는 AI 요약에 거의 없다 (1만 개 이상 중 각각 15번, 17번). 사람이 쓴 긴 요약은 대체로 잡담형이다.

## F. 문장부호 [scan]
- F1 쉼표 + 강조 부사로 문장 끝내기: "The cook stirred the pot, vigorously." / "Expect someone to say so. Loudly." (중)
- F2 엠대시 (—): 위키에서는 "과거 지표"다. 개수보다 남용 여부, 큰 편집에만 나오는지, 그 사용자의 평소 문체와 갑자기 달라졌는지를 봐라 (약). Gemini AI 개요에는 아직 많다.
- F3 엠대시 양옆 띄어쓰기: 반박이 있어서 논쟁 중이다. 신호로 쓰지 마라.

## G. 토론·댓글 답변 공식 (중~강)
- G1 순서 패턴: WP:AIUNDERSTAND("I understand the concerns…") → WP:MYINTENTISTO("My intention was to…") → WP:AIUNSURE("If I am mistaken…") → WP:IMHAPPYTO("I'm happy to revise…"). 순서대로 다 나오면 강.
- G2 반려 후 대응 틀: WP:IWROTEIT("I wrote this myself"), WP:LETSFOCUSON("Let's focus on the content") (중)
- G3 맥락 혼동: 한 답변 안에서 롤플레이, 가정, 훈계, 이메일 형식(인사말/서명)이 섞임 (중)
- G4 AI 출력을 접어 둔 템플릿이 이미 붙은 토론 (참고 정보)
- G5 AIDISCLAIMER: "If the sources do not support a point…", 정보 부족을 굳이 밝히는 면책 문구 (중)
- 휴머나이저는 본문은 다듬어도 이 기능 구조(순서)는 못 지운다. 그래서 토론 페이지가 제일 잘 걸린다.

## H. 사용자명 (약, 보조 증거만)
- 자기 활동을 그대로 넣은 CamelCase + 숫자: EditContrib88, WikiDraftHelper, PageReviewer74, MovieDraftEditor, ContentSage
- 유료 편집자(UPE)의 오래된 관행과 겹친다. 단독으로는 아무 의미가 없다.

## I. 시기별 상투어 [scan]
- 2023 ChatGPT: "journey"(investment/entrepreneurial journey), "key milestone", "underscores", "within the ... landscape", "a testament to", "plays a pivotal role" (중)
- 2023 AIATTR: 반려당한 뒤 갑자기 "independent reliable sources"를 언급함 (중)

## J. 신호로 쓰면 안 되는 것
- 워터마크: 눈에 보이지 않는 통계적 신호다. 눈으로 판별할 수 없다.
- 유출됐다고 주장하는 시스템 프롬프트에만 근거한 패턴: 검증이 안 됐다.
- 일반적인 능동태, 평범한 하이픈 복합어, "well-known" 수준의 단어
