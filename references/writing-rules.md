# ASD-STE100 원본 규칙 요약과 출처

이 파일은 원본 스킬(danyuchn/asd-ste100-skill, MIT)의 `references/writing-rules.md`를 한국어로 요약했다. ASD-STE100 공개 설명의 규칙 **범주**를 풀어 쓴 것이다. 표준 본문과 약 900단어 사전을 옮기지 않는다. 정식 문서는 공식 사이트에서 무료로 신청한다.

## ASD-STE100이란

ASD-STE100은 통제 자연어(controlled natural language)다. 1986년 AECMA 문서 PSC-85-16598로 처음 나왔다. 지금은 ASD(유럽 항공우주·방위산업협회)가 관리한다. 영어가 모국어가 아닌 정비사가 많은 유럽 항공사들이 잘못 읽을 수 없는 정비 문서를 요청해서 만들었다. 정비 지시를 잘못 읽으면 사람이 죽을 수 있기 때문이다. STEMG(Simplified Technical English Maintenance Group)가 관리한다. Issue 6(2013)부터 무료로 받을 수 있다. 현재판은 Issue 9(2025년 1월)다.

## 구성

- **글쓰기 규칙 53개, 9개 절.** 단어 선택, 문법, 문장 구조, 문체.
- **사전.** 승인 단어 약 900개. 단어마다 뜻 하나, 품사 하나. 피할 단어 약 1,200개와 대체어.
- **용어 허용.** 조직은 기본 사전 밖의 기술 명사·동사를 자기 사전으로 정할 수 있다.

## 규칙 범주 (요약)

**단어 선택**
- 승인 단어만, 승인된 뜻과 품사로 쓴다.
- 한 단어에 뜻 하나. 문맥으로 뜻을 가리지 않는다.
- 더 쉽고 짧고 흔한 말을 쓴다.
- 동작은 승인 동사로 쓴다. 동사에서 나온 명사로 쓰지 않는다(Rule 3.7).
- 동사와 전치사를 붙인 구동사를 만들지 않는다(Rule 9.3).

**동사 형태**
- 허용: 부정사, 명령형, 단순 현재, 단순 과거, 단순 미래, 형용사로 쓰는 과거분사.
- 현재완료·과거완료 등 복합 형태는 쓰지 않는다.
- 「-ing」는 기술 명사로만 쓴다.

**태**
- 절차와 지시는 능동태.
- 수동태는 설명문에서, 행위자를 모르거나 상관없을 때만.

**문장 구조**
- 한 문장에 지시 하나.
- 절차·지시는 약 20단어, 설명은 약 25단어 이하.
- 줄이려고 문장 성분(동사, 주어, 관사)을 빼지 않는다.
- 명사 나열은 3단어까지.
- 세미콜론은 쓰지 않는다(Rule 8.1). 나머지 표준 문장 부호는 쓸 수 있다.

**문단과 문서 구조**
- 한 문단에 한 주제. 6문장 이하.
- 순서·조건·복잡한 나열은 세로 목록으로.

**안전 지시**
- 안전 지시는 명령이나 조건으로 시작한다. 문장 가운데에 묻지 않는다.

## 이 한국어판이 이 범주를 어떻게 옮겼는지

`korean-rules.md`에 규칙마다 [원본] [파생] [제외]로 표시했다.

## 출처

- [ASD-STE100 공식 사이트](https://www.asd-ste100.org/)
- [ASD-STE100 — About STE](https://www.asd-ste100.org/about_STE.html)
- [ASD Europe — Simplified Technical English](https://www.asd-europe.org/standards-specifications/simplified-technical-english/)
- [Simplified Technical English — Wikipedia](https://en.wikipedia.org/wiki/Simplified_Technical_English)
- [TechScribe — ASD-STE100 Simplified Technical English](https://www.techscribe.co.uk/techw/asd-simplified-technical-english.htm)
- [SKYbrary — Simplified Technical English (STE)](https://skybrary.aero/articles/simplified-technical-english-ste)
- 원본 스킬: [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (MIT)
- 다른 언어판(구성 참고): [erwinete/asd-ste100-ru](https://github.com/erwinete/asd-ste100-ru), [g4lb/asd-ste100-hebrew-skill](https://github.com/g4lb/asd-ste100-hebrew-skill), [jshsinaga/asd-ste100-indonesian-skill](https://github.com/jshsinaga/asd-ste100-indonesian-skill)
