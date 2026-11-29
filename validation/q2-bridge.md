# Claude Code 처음 설치하기

Claude Code는 터미널에서 쓰는 코딩 에이전트입니다. 설치 방법은 여러 가지입니다. 아래는 기본 방법입니다.

## 준비물

- macOS, Linux, Windows(WSL 포함) 중 하나가 필요합니다.
- 터미널이 필요합니다.
- Claude 계정 또는 Anthropic API 키가 필요합니다.

## 설치 단계

1. 터미널을 엽니다.
2. 운영체제에 맞는 명령어를 실행합니다.
   - macOS, Linux, WSL: `curl -fsSL https://claude.ai/install.sh | bash`
   - Windows PowerShell: `irm https://claude.ai/install.ps1 | iex`
3. 새 터미널을 엽니다.
4. `claude --version`을 실행합니다. 버전 번호가 나오면 설치가 끝난 것입니다.

## npm으로 설치하기

Node.js가 이미 있으면 npm으로 설치할 수 있습니다. Node.js 버전 요구 사항은 공식 문서에서 확인하세요.

```
npm install -g @anthropic-ai/claude-code
```

## 처음 실행하기

1. 작업할 프로젝트 폴더로 이동합니다: `cd your-project`
2. `claude`를 실행합니다.
3. 처음 실행하면 로그인 화면이 나옵니다. 화면의 안내를 따라 로그인합니다.
4. 로그인하면 프롬프트가 나타납니다. 여기에 요청을 입력합니다. 예: 「이 프로젝트의 구조를 설명해 줘」

## 문제가 생기면

- `claude` 명령어를 찾을 수 없다고 나오면 터미널을 다시 엽니다. 그래도 안 되면 설치 폴더가 `PATH`에 있는지 확인합니다.
- 설치 명령어는 바뀔 수 있습니다. 실패하면 공식 문서의 최신 안내를 확인하세요.