# asd-ste100-ko — ASD-STE100 원칙을 한국어 답에

AI에게 한국어로 답을 받을 때, 항공 정비 문서용 통제 영어 표준 [ASD-STE100](https://www.asd-ste100.org/)(Simplified Technical English)의 원칙을 한국어 문법에 맞게 옮겨 적용하는 에이전트 스킬입니다.

영어판 원본 [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill)(MIT)을 한국어로 옮겼습니다. 영어 승인 사전은 한국어에 그대로 쓸 수 없습니다. 그래서 원본의 규칙을 하나씩 보고, 한국어에서 같은 문제가 생기는 모양(피동, 명사화, 「~에 대한」, 지시어, 연결 어미로 이은 긴 문장, 외래어 표기 혼용)에 맞춰 다시 썼습니다.

> ASD-STE100은 영어만 정의합니다. 한국어 ASD-STE100은 없습니다. 이 스킬의 한국어 규칙은 이 프로젝트가 옮긴 것이고, ASD가 정한 규칙이 아닙니다.

## 무엇을 하나

- 질문에 대한 설명을 처음부터 STE 원칙으로 씁니다.
- 이미 있는 한국어 글(오류 메시지, 도구 설명, 절차, 에이전트 지시, 시스템 프롬프트)을 오해 없게 고칩니다.
- 기본 출력은 결과 글만입니다. 「무엇을 고쳤는지 보여 줘」라고 하면 규칙 표를 출력합니다.

## 세 모드

| 모드 | 이렇게 요청 | 결과 |
|---|---|---|
| 엄격 | 「STE로 설명해 줘」 「ASD-STE100 100%로」 | 비유 없이 짧은 단문과 목록. 같은 대상은 끝까지 같은 단어 |
| 80% | 「80% STE로 설명해 줘」 | 구조 규칙은 지키고, 예시와 비유 하나 정도는 남김 |
| bridge | 「bridge 모드로」 「영어 STE로 쓰고 한국어로 옮겨 줘」 | 80% STE 영어 초안을 쓰고 문장 구조 그대로 한국어로 옮김 |

bridge는 같은 질문으로 여러 방법을 비교했을 때 가장 잘 읽힌 흐름을 그대로 모드로 만든 것입니다. 실제 비교 결과는 [VALIDATION.md](VALIDATION.md)에 있습니다.

## 전후 예시

| 전 | 후 (엄격) |
|---|---|
| 요청 처리 과정에 있어서 데이터 형식의 불일치로 인한 오류가 발생했을 수도 있을 것으로 보이며, 이는 구버전 클라이언트 사용에 의해 야기되었을 가능성이 있습니다. | 요청이 실패했을 수 있습니다. 데이터 형식이 서버가 기대하는 형식과 다를 수 있습니다. 클라이언트 버전이 오래되면 이 문제가 생길 수 있습니다. 클라이언트 버전을 확인하세요. |

「~했을 수 있습니다」는 그대로 둡니다. 확신의 정도는 내용이기 때문입니다. 예시는 [examples/before-after.md](examples/before-after.md)에 더 있습니다.

## 주요 한국어 규칙

전체 규칙과 근거: [references/korean-rules.md](references/korean-rules.md). 규칙마다 원본에서 그대로 가져왔는지(**원본**), 원본 규칙을 한국어에 맞게 바꿨는지(**파생**), 옮기지 않았는지(**제외**)를 표시했습니다.

- 문장 길이: 절차 15어절·50자, 설명 18어절·65자 이하(공백 제외). 원본의 20단어·25단어를 영어·한국어 번역 한 쌍에서 잰 비율로 옮긴 값입니다.
- 행위자가 있으면 능동형. 「~에 의해 ~되다」를 쓰지 않습니다.
- 한 문장에 한 생각. 「~하고 ~하며 ~하는데」로 잇지 않습니다.
- 명사화 금지: 「분석을 수행합니다」 → 「분석합니다」. 「~에 대한」 「~에 있어서」 「~을 통해」 남용 금지.
- 지시어 남용 금지: 가리킬 대상이 둘 이상이면 「이것」 「해당」 대신 이름을 다시 씁니다.
- 조건은 문장 앞에. 「단, ~경우」로 뒤에 붙이지 않습니다.
- 단계가 셋 이상이면 번호 목록.
- 한자어·외래어 용어는 표기 하나로 정하고, 원어는 처음 한 번만 괄호로 붙입니다.
- 「~ㄹ 수 있다」 「보통」 같은 확신 표현은 지우지 않습니다.

원본의 구동사 금지와 현재완료 금지는 한국어 문법에 대응하는 구조가 없어서 옮기지 않았습니다.

## 설치

### Claude Code

```bash
git clone https://github.com/Zeka-0337/asd-ste100-ko-skill ~/.claude/skills/asd-ste100-ko
```

또는 이 폴더를 `~/.claude/skills/asd-ste100-ko/`에 복사합니다. 한 프로젝트에만 쓰려면 그 프로젝트의 `.claude/skills/asd-ste100-ko/`에 둡니다. 폴더 안에 `SKILL.md`가 바로 있어야 합니다.

플러그인으로 설치하려면 Claude Code에서 다음을 실행합니다.

```
/plugin marketplace add https://github.com/Zeka-0337/asd-ste100-ko-skill
/plugin install asd-ste100-ko
```

### Codex

```bash
git clone https://github.com/Zeka-0337/asd-ste100-ko-skill ~/.agents/skills/asd-ste100-ko
```

한 저장소에만 쓰려면 그 저장소의 `.agents/skills/asd-ste100-ko/`에 둡니다. 예전 Codex 버전은 `~/.codex/skills/`를 읽습니다.

### 다른 도구

`SKILL.md` 본문을 시스템 프롬프트나 프로젝트 지침에 붙여 넣어도 됩니다. `references/`를 읽을 수 없는 환경에서도 `SKILL.md` 안의 요약 규칙만으로 동작하게 썼습니다.

## 사용 예

```
LLM의 컨텍스트 윈도우가 뭐야? STE로 설명해 줘.
80% STE로, 깃 리베이스를 설명해 줘.
bridge 모드로, 도커 볼륨이 뭔지 알려 줘.
이 오류 메시지를 STE 원칙으로 고쳐 줘: …
무엇을 고쳤는지 표로 보여 줘.
```

## 검사기

`scripts/ko-ste-check.py`는 표준 라이브러리만 쓰는 검사기입니다. 문장 수·평균 문장 길이를 재고, 세미콜론, 긴 문장, 명사화, 「~에 있어서」, 헤지 겹치기, 과장 형용사, 지시어, 피동 후보를 찾습니다.

```bash
python scripts/ko-ste-check.py 답.md
python scripts/ko-ste-check.py --mode 80 답.md   # 길이 초과를 권고로만
python scripts/ko-ste-check.py --stats-only 답.md
cat 답.md | python scripts/ko-ste-check.py --json
```

형태소 분석기를 쓰지 않아서 일부 규칙만 봅니다. 피동·지시어는 후보만 찾습니다(「안 됩니다」도 걸립니다). 뜻이 바뀌었는지, 확신 정도가 유지됐는지는 보지 않습니다. 위반 0건이 내용이 맞다는 뜻은 아닙니다.

## 한계

- 형식을 고칠 뿐 내용을 고치지 않습니다. 할 말이 없는 문단은 짧고 깨끗한 빈 문단이 됩니다.
- 짧은 문장은 사실 오류를 숨기지 않습니다. 오히려 짧게 단정하다가 틀릴 수 있습니다. 버전·명령어·가격처럼 바뀌는 사실은 따로 확인하세요.
- 인증된 STE 문서 도구가 아닙니다.

## 출처

- 원본 스킬: [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (MIT)
- 구성 참고: [러시아어판](https://github.com/erwinete/asd-ste100-ru), [히브리어판](https://github.com/g4lb/asd-ste100-hebrew-skill), [인도네시아어판](https://github.com/jshsinaga/asd-ste100-indonesian-skill)
- ASD-STE100 자료: [references/writing-rules.md](references/writing-rules.md)

## 라이선스

MIT — [LICENSE](LICENSE). 원본 저작권 표기를 유지합니다.
