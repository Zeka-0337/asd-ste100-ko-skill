#!/usr/bin/env python3
"""ko-ste-check: 한국어 STE 글의 문장 통계와 기계적으로 찾을 수 있는 위반을 보고한다.

표준 라이브러리만 쓴다. 사용법:
  python ko-ste-check.py 파일.md [파일2.md ...]
  cat 답.md | python ko-ste-check.py
  python ko-ste-check.py --stats-only 파일.md   # 통계만
  python ko-ste-check.py --json 파일.md
  python ko-ste-check.py --mode 80 파일.md      # 80% 모드: 길이 초과를 권고로만 보고

세는 법
- 마크다운 기호(#, 목록 표시, **, `, >, 표의 |)를 뺀다. 코드 블록은 세지 않는다.
- 제목 줄은 문장으로 세지 않는다. 글자 수에는 넣는다.
- 목록 한 줄, 문단 한 줄을 한 단위로 보고, 그 안을 . ? ! 로 나눈다.
  숫자 사이의 점(0.75)과 쉼표(200,000)는 나누지 않는다.
- 글자 수는 공백 제외. 어절은 공백으로 나눈 덩어리.

이 검사기는 문장 구조 일부만 본다. 뜻이 바뀌었는지, 양태가 유지됐는지는 보지 않는다.
위반 0건은 「설정한 기계 검사에서 걸린 것이 없다」는 뜻일 뿐이다.
"""
import argparse
import json
import re
import sys

# (어절, 공백 제외 글자) — references/korean-rules.md 「문장 길이」 참고.
# 원본의 영어 기준(절차 20단어, 설명 25단어)을 영어·한국어 번역 한 쌍에서 잰
# 비율(1단어 ≈ 0.73어절 ≈ 2.6글자)로 옮긴 값이다. ASD가 정한 값이 아니다.
LIMITS = {"procedure": (15, 50), "description": (18, 65)}

# (규칙 이름, 정규식, 등급) — hard: 고칠 것, advisory: 사람이 판단
PATTERNS = [
    ("semicolon", r";", "hard"),
    ("nominalization", r"(을|를)\s*(수행|진행|실시|시행)(하|했|합|해|할|된|됩)", "hard"),
    ("nominalization", r"하는\s*것이\s*(가능|필요|중요)", "hard"),
    ("nominalization", r"(이|가)\s*가능(하|합|해)", "advisory"),
    ("about-overuse", r"에\s*대한", "advisory"),
    ("about-overuse", r"에\s*대해(서)?", "advisory"),
    ("translationese", r"에\s*있어(서)?", "hard"),
    ("translationese", r"(을|를)\s*통(해|하여)", "advisory"),
    ("translationese", r"(을|를)\s*가지(고\s*있|는)", "advisory"),
    ("hedge-stack", r"(ㄹ|을|할|될|있을)\s*수도?\s*있을\s*(것|거)\s*(으로|같)", "hard"),
    ("hedge-stack", r"(것|거)\s*으로\s*(보입|보인|판단됩|생각됩|예상됩)", "hard"),
    ("hedge-stack", r"라고\s*할\s*수\s*있", "hard"),
    ("filler", r"(참고로|중요한\s*점은|주목할\s*점은|알아두셔야\s*할\s*점은)", "advisory"),
    ("marketing", r"(혁신적|획기적|강력한|매끄러운|원활한|최첨단|압도적|놀라운|완벽한|손쉽게|간편하게)", "hard"),
    ("passive", r"[가-힣](되었|되어|된다|됩니다|돼요|됐|되는|받았|받는다|당했|당한)", "advisory"),
    ("demonstrative", r"(^|\s)(이것|그것|저것|이는|이를|이에|해당|위의|아래의|전술한|상기)(\s|$|을|를|이|가|은|는|의)", "advisory"),
    ("double-past", r"었었|았었|였었", "hard"),
]

INSTRUCTION_END = re.compile(r"(세요|십시오|하라|해라|합시다)[.!]?$")
SENT_SPLIT = re.compile(r"(?<!\d)([.?!。])(?!\d)\s*")


def strip_markdown(text):
    lines, in_code = [], False
    for raw in text.splitlines():
        if raw.strip().startswith("```") or raw.strip().startswith("~~~"):
            in_code = not in_code
            continue
        if in_code:
            continue
        line = raw.strip()
        if not line or re.fullmatch(r"[|\-: ]+", line) or re.fullmatch(r"-{3,}|\*{3,}", line):
            continue
        heading = line.startswith("#")
        line = re.sub(r"^#+\s*", "", line)
        line = re.sub(r"^>\s*", "", line)
        line = re.sub(r"^([-*+]|\d+[.)])\s+", "", line)
        line = line.replace("**", "").replace("__", "").replace("`", "")
        line = line.strip("| ").replace(" | ", " ")
        if line:
            lines.append((heading, line))
    return lines


def split_sentences(line):
    parts, buf = [], ""
    for chunk in SENT_SPLIT.split(line):
        if chunk in ".?!。":
            buf += chunk
            parts.append(buf.strip())
            buf = ""
        else:
            buf += chunk
    if buf.strip():
        parts.append(buf.strip())
    return [p for p in parts if re.search(r"[가-힣A-Za-z0-9]", p)]


def analyze(text, mode):
    units = strip_markdown(text)
    chars = sum(len(re.sub(r"\s", "", l)) for _, l in units)
    sentences = []
    for heading, line in units:
        if heading:
            continue
        sentences.extend(split_sentences(line))
    findings = []
    for s in sentences:
        eojeol = len(s.split())
        nchar = len(re.sub(r"\s", "", s))
        kind = "procedure" if INSTRUCTION_END.search(s) else "description"
        max_e, max_c = LIMITS[kind]
        if eojeol > max_e or nchar > max_c:
            level = "hard" if mode == "strict" else "advisory"
            findings.append({"rule": "sentence-length", "level": level, "text": s,
                             "detail": f"{eojeol}어절/{nchar}자 > {kind} 기준 {max_e}어절/{max_c}자"})
        for name, pat, level in PATTERNS:
            m = re.search(pat, s)
            if m:
                findings.append({"rule": name, "level": level, "text": s, "detail": m.group(0)})
    n = len(sentences)
    sent_chars = [len(re.sub(r"\s", "", s)) for s in sentences]
    sent_eojeol = [len(s.split()) for s in sentences]
    stats = {
        "chars_no_space": chars,
        "sentences": n,
        "avg_chars_per_sentence": round(sum(sent_chars) / n, 1) if n else 0,
        "avg_eojeol_per_sentence": round(sum(sent_eojeol) / n, 1) if n else 0,
        "max_chars_in_sentence": max(sent_chars) if n else 0,
    }
    return stats, findings


def main():
    ap = argparse.ArgumentParser(description="한국어 STE 글 통계와 기계 검사")
    ap.add_argument("files", nargs="*")
    ap.add_argument("--mode", choices=["strict", "80"], default="strict")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--stats-only", action="store_true")
    ap.add_argument("--disable", default="", help="끌 규칙 이름, 쉼표로 구분")
    args = ap.parse_args()
    disabled = {r.strip() for r in args.disable.split(",") if r.strip()}
    sources = [(f, open(f, encoding="utf-8").read()) for f in args.files] or [("<stdin>", sys.stdin.read())]
    report, hard = {}, 0
    for name, text in sources:
        stats, findings = analyze(text, args.mode)
        findings = [f for f in findings if f["rule"] not in disabled]
        hard += sum(f["level"] == "hard" for f in findings)
        report[name] = {"stats": stats, "findings": [] if args.stats_only else findings}
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for name, r in report.items():
            s = r["stats"]
            print(f"{name}: 글자 {s['chars_no_space']} · 문장 {s['sentences']} · 평균 {s['avg_chars_per_sentence']}자/{s['avg_eojeol_per_sentence']}어절 · 최장 {s['max_chars_in_sentence']}자")
            for f in r["findings"]:
                print(f"  [{f['level']}] {f['rule']}: {f['detail']} — {f['text']}")
    sys.exit(1 if hard and not args.stats_only else 0)


if __name__ == "__main__":
    main()
