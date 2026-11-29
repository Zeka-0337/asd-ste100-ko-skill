# Claude Code 처음 설치하기

## 1. 설치 (권장: 네이티브 설치 스크립트)

**macOS / Linux / WSL** (현재 환경은 WSL이라 이 방법이 맞습니다):
```bash
curl -fsSL https://claude.ai/install.sh | bash
```

**Windows PowerShell:**
```powershell
irm https://claude.ai/install.ps1 | iex
```

**대안 (npm, Node.js 18+ 필요):**
```bash
npm install -g @anthropic-ai/claude-code
```

**macOS Homebrew:**
```bash
brew install --cask claude-code
```

## 2. 설치 확인
```bash
claude --version
```
명령어를 찾을 수 없다면 터미널을 새로 열거나 `PATH`에 설치 경로(보통 `~/.local/bin`)가 있는지 확인하세요.

## 3. 처음 실행 & 로그인
프로젝트 폴더로 이동해서 실행합니다:
```bash
cd your-project
claude
```
처음 실행하면 로그인 안내가 나옵니다. 브라우저가 열리면 다음 중 하나로 인증하세요:
- Claude 구독 계정 (Pro/Max/Team/Enterprise)
- Anthropic Console 계정 (API 과금)
- Bedrock / Vertex AI 등 클라우드 제공자

## 4. 시작 팁
- `/init` : 프로젝트용 `CLAUDE.md` 생성
- `/help` : 명령어 목록
- `/model` : 모델 변경
- `/code-review` : 코드 리뷰
- 자연어로 요청하면 됩니다. 예: "이 프로젝트 구조 설명해 줘"

## 5. 업데이트
```bash
claude update
```

설치 중 오류가 나면 에러 메시지를 알려 주세요. 같이 해결해 드리겠습니다.