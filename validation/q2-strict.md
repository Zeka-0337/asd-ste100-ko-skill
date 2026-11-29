# Claude Code 처음 설치하기

Claude Code는 터미널에서 쓰는 코딩 에이전트입니다.

## 준비

- Claude 계정이 필요합니다. 계정 종류에 따라 유료 구독이 필요할 수 있습니다.
- 터미널을 엽니다.

## 설치 (macOS, Linux, WSL)

1. 터미널을 여세요.
2. 아래 명령을 실행하세요.

   ```bash
   curl -fsSL https://claude.ai/install.sh | bash
   ```

3. 터미널을 닫고 다시 여세요.
4. 아래 명령을 실행하세요. 버전 번호가 나오면 설치가 끝난 것입니다.

   ```bash
   claude --version
   ```

## 설치 (Windows)

PowerShell에서 아래 명령을 실행하세요.

```powershell
irm https://claude.ai/install.ps1 | iex
```

## 다른 방법: npm

Node.js 18 이상이 필요합니다. 아래 명령을 실행하세요.

```bash
npm install -g @anthropic-ai/claude-code
```

## 처음 시작하기

1. 작업할 프로젝트 폴더로 이동하세요.

   ```bash
   cd 프로젝트_폴더_경로
   ```

2. 아래 명령을 실행하세요.

   ```bash
   claude
   ```

3. 첫 실행에서 로그인 안내가 나옵니다. 안내에 따라 브라우저에서 로그인하세요.
4. 로그인 후 터미널에서 요청을 입력하세요.

## 문제가 있을 때

- `claude` 명령을 찾을 수 없다고 나오면, 터미널을 닫고 다시 여세요.
- 그래도 같으면, 설치 위치가 `PATH`에 없을 수 있습니다. 공식 문서의 문제 해결 항목을 확인하세요.

설치 명령과 요구 사항은 바뀔 수 있습니다. 실행하기 전에 공식 문서의 설치 안내와 비교하세요.