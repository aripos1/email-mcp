"""email-mcp 로컬 스모크 테스트.

MCP 프로토콜 경유 없이 send_mail 툴의 내부 로직을 직접 호출해
SMTP 설정·네트워크·앱 암호가 유효한지 확인합니다.

사용:
    cd MCP/email-mcp
    .venv 활성화 + pip install -e . 선행
    .env 작성 후:
        python scripts/smoke_test.py dahon@atdev.co.kr
"""
from __future__ import annotations

import asyncio
import sys

from email_mcp.server import send_mail_impl


async def main(recipient: str) -> None:
    result = await send_mail_impl(
        to=recipient,
        subject="[email-mcp] 스모크 테스트",
        body_html=(
            "<h2>email-mcp 스모크 테스트</h2>"
            "<p>이 메일이 도착했다면 SMTP 설정·앱 암호가 정상입니다.</p>"
            "<ul><li>서버 코드 경로로 호출</li><li>MCP 프로토콜 미사용</li></ul>"
        ),
    )
    print(result)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/smoke_test.py <recipient_email>")
        sys.exit(1)
    asyncio.run(main(sys.argv[1]))
