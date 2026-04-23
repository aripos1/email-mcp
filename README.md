# email-mcp

SMTP 기반 이메일 발송 MCP 서버. Gmail 앱 암호 사용을 권장하며, 다른 SMTP 서버도 호환됩니다.

## 제공 툴

| 이름 | 설명 |
|---|---|
| `send_mail` | HTML 본문 이메일 발송 |

## 설정 (환경변수)

| 변수 | 필수 | 기본값 | 설명 |
|---|---|---|---|
| `SMTP_HOST` | ✗ | `smtp.gmail.com` | SMTP 서버 |
| `SMTP_PORT` | ✗ | `587` | SMTP 포트 (STARTTLS) |
| `SMTP_USER` | ✓ | — | 발송자 계정 (예: `you@gmail.com`) |
| `SMTP_PASS` | ✓ | — | Gmail 앱 암호 16자리 |
| `FROM_ADDRESS` | ✗ | `SMTP_USER` 값 | 발송자 표시 주소 |

## Gmail 앱 암호 발급

1. Google 계정 2단계 인증 활성화
2. https://myaccount.google.com/apppasswords 접속
3. 앱 이름(예: `email-mcp`) 입력 → 생성
4. 표시된 16자리 문자열을 `SMTP_PASS`로 저장 (공백 제거)

## 설치·실행

```bash
cd MCP/email-mcp
python -m venv .venv
.\.venv\Scripts\activate      # Windows
# source .venv/bin/activate    # macOS/Linux
pip install -e .

cp .env.example .env           # .env 작성
python -m email_mcp
```

## MCP 클라이언트 연결 예시 (stdio)

```json
{
  "email": {
    "command": "python",
    "args": ["-m", "email_mcp"],
    "transport": "stdio",
    "env": {
      "SMTP_USER": "you@gmail.com",
      "SMTP_PASS": "앱 암호 16자리",
      "FROM_ADDRESS": "you@gmail.com"
    }
  }
}
```

## MCP Inspector 단독 테스트

```bash
npx @modelcontextprotocol/inspector python -m email_mcp
```

## 보안 메모

- `.env` 파일은 커밋하지 말 것 (`.gitignore`로 차단됨)
- 앱 암호는 Google 계정 비밀번호가 아님 — 2단계 인증 후 별도 발급된 16자리
- 초기 테스트는 본인 계정 → 본인 계정으로만 권장
