#!/usr/bin/env python3
"""AI 글쓰기 신호 후보 스캐너.

사용법: python3 scan.py <텍스트파일>   (또는 표준입력)
정규식으로 찾은 후보만 출력한다. 최종 판단은 문맥을 보고 사람(또는 Claude)이 한다.
"""
import re
import sys

# (카탈로그 ID, 강도, 설명, 정규식)
PATTERNS = [
    ("A1", "중", "콜론으로 터뜨리기", r"here'?s the (crazy|best|wild|kicker|catch|real|surprising)[^:.\n]{0,20}(part|thing)?\s*:"),
    ("A2", "중", "가짜 통찰", r"(nobody|no one) (tells you|talks about|expected|expects)|the part (that )?(they|nobody|no one) (don'?t |doesn'?t )?tells? you"),
    ("A3", "중", "where it gets interesting", r"this is where it gets (interesting|weird|good)"),
    ("A4", "중", "useful part / important distinction", r"the useful part is|that is useful context|the important distinction"),
    ("A5", "중", "Here's the thing / The truth is", r"\bhere'?s the thing\b|\bthe truth is\b"),
    ("A6", "약", "짧은 단정 끊기", r"(?:^|[.!?]\s)(No one asked|No one pays attention|Nobody noticed)\."),
    ("B1", "강", "마크다운 굵게 (위키 소스일 때만 강, 일반 글이면 무시)", r"\*\*[^*\n]{1,80}\*\*"),
    ("B2", "중", "이모지", r"[\U0001F300-\U0001FAFF\u2600-\u27BF]"),
    ("B3", "중", "둥근 모서리 서식", r"border-radius"),
    ("B6", "중", "설명형 HTML 주석", r"<!--\s*[A-Z][^>]{5,80}\((?:Extra )?(?:Large|Small|Medium)\)\s*-->|<!--\s*(Main|Section|Header|Intro)\b[^>]*-->"),
    ("C1", "중", "무생물 주어 + hold/carry/remember 류 동사 (문맥 확인 필요)",
     r"\b(?:the|a|an|each|every|this|that|no)\s+(?!(?:user|editor|person|man|woman|author|reviewer)\b)[a-z]+(?:\s[a-z]+)?\s+(?:holds?|carries|carry|remembers?|rests? on|decides?|owns?)\b"),
    ("C3", "중", "쿨가이 '하지 않는 것' 문장", r"\bnothing (is|gets) \w+ unless\b|\bnothing retracted\b|\bnever destroyed\b|\bnothing (is )?(lost|dropped|skipped) silently\b"),
    ("D", "중", "주체 흐리는 수동태 (AICONNECT)", r"according to (the )?(information|sources) available|has been associated with|is known for (his|her|their) involvement"),
    ("E2", "중", "편집 요약 상투어", r"\bexpanded and \w+ed\b|\bmajor expansion:|\badded sourced\b"),
    ("E3", "중", "2025 편집 요약 상투어", r"edited for clarity and flow|improved (readability|flow) and clarity"),
    ("F1", "중", "쉼표 + 강조 부사로 문장 끝", r",\s+[a-z]+ly[.!]|(?:^|[.!?]\s)[A-Z][a-z]+ly\.(?:\s|$)"),
    ("F2", "약", "엠대시", r"\u2014"),
    ("G1a", "중", "AIUNDERSTAND", r"\bI (fully )?understand (the|your) concerns?\b"),
    ("G1b", "중", "MYINTENTISTO", r"\bmy (intention|intent|goal) (was|is) (to|not)\b"),
    ("G1c", "중", "AIUNSURE", r"\bif I (am|was|have been) mistaken\b|\bI may have (misunderstood|been mistaken)\b"),
    ("G1d", "중", "IMHAPPYTO", r"\bI(?:'m| am| would be) (more than )?happy to\b"),
    ("G2", "중", "IWROTEIT / LETSFOCUSON", r"\bI wrote (this|it) myself\b|\blet'?s focus on the (content|substance)\b"),
    ("G5", "중", "AIDISCLAIMER 류", r"sources (do not|don'?t) (support|confirm)|I could not (find|verify) (any )?(independent|reliable)"),
    ("I1", "중", "2023 ChatGPT 상투어",
     r"\b(entrepreneurial|investment|professional|creative) journey\b|\bkey milestone\b|\bunderscores\b|\bwithin the [a-z]+ landscape\b|\ba testament to\b|\bpivotal role\b"),
    ("I2", "중", "AIATTR: 독립적 신뢰 출처 언급", r"independent,? reliable sources"),
]

CASE_SENSITIVE = {"A6", "F1"}  # 문장 시작 대문자를 봐야 하는 패턴
COMPILED = [
    (i, s, d, re.compile(p, re.MULTILINE if i in CASE_SENSITIVE else re.IGNORECASE | re.MULTILINE))
    for i, s, d, p in PATTERNS
]


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def main():
    text = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
    hits = []
    for pid, strength, desc, rx in COMPILED:
        for m in rx.finditer(text):
            hits.append((line_of(text, m.start()), pid, strength, desc, m.group(0).strip()))
    hits.sort()

    words = len(re.findall(r"\b\w+\b", text))
    dashes = text.count("\u2014")
    print(f"# 스캔 결과: 단어 {words}개, 후보 {len(hits)}개, 엠대시 {dashes}개"
          + (f" (100단어당 {dashes * 100 / words:.2f})" if words else ""))
    if not hits:
        print("정규식 후보 없음. 구조적 신호(무생물 주어, 쿨가이 말투, 답변 순서)는 직접 확인할 것.")
        return
    counts = {}
    for _, pid, strength, _, _ in hits:
        counts.setdefault(strength, set()).add(pid)
    print("강도별 서로 다른 패턴 수: " + ", ".join(f"{k}={len(v)}" for k, v in sorted(counts.items())))
    g = {pid for _, pid, *_ in hits if pid.startswith("G1")}
    if len(g) >= 3:
        print(f"!! 토론 답변 공식 {len(g)}/4개 동시 등장 (G1, 강 신호 후보)")
    print()
    for ln, pid, strength, desc, frag in hits:
        print(f"L{ln:<4} [{pid}|{strength}] {desc}: \"{frag[:80]}\"")


if __name__ == "__main__":
    main()
