import os
from email.message import EmailMessage

import aiosmtplib
from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv()

mcp = FastMCP("email-mcp")


def _config() -> dict:
    user = os.getenv("SMTP_USER")
    password = os.getenv("SMTP_PASS")
    if not user or not password:
        raise RuntimeError("SMTP_USER / SMTP_PASS 환경변수가 설정되어야 합니다.")
    return {
        "host": os.getenv("SMTP_HOST", "smtp.gmail.com"),
        "port": int(os.getenv("SMTP_PORT", "587")),
        "user": user,
        "password": password,
        "from_address": os.getenv("FROM_ADDRESS", user),
    }


async def send_mail_impl(
    to: str,
    subject: str,
    body_html: str,
    cc: list[str] | None = None,
    bcc: list[str] | None = None,
) -> dict:
    """MCP 프로토콜과 무관하게 호출 가능한 실제 발송 로직."""
    if cc and len(cc) > 5:
        return {"ok": False, "error": "cc 수신자는 최대 5개"}
    if bcc and len(bcc) > 5:
        return {"ok": False, "error": "bcc 수신자는 최대 5개"}

    try:
        cfg = _config()
    except RuntimeError as e:
        return {"ok": False, "error": str(e)}

    msg = EmailMessage()
    msg["From"] = cfg["from_address"]
    msg["To"] = to
    msg["Subject"] = subject
    if cc:
        msg["Cc"] = ", ".join(cc)
    msg.set_content("이 메시지는 HTML 형식입니다. HTML 지원 클라이언트에서 확인하세요.")
    msg.add_alternative(body_html, subtype="html")

    recipients = [to] + (cc or []) + (bcc or [])

    try:
        await aiosmtplib.send(
            msg,
            hostname=cfg["host"],
            port=cfg["port"],
            username=cfg["user"],
            password=cfg["password"],
            start_tls=True,
            recipients=recipients,
        )
    except Exception as e:
        return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    return {"ok": True, "to": to, "subject": subject, "cc_count": len(cc or []), "bcc_count": len(bcc or [])}


@mcp.tool()
async def send_mail(
    to: str,
    subject: str,
    body_html: str,
    cc: list[str] | None = None,
    bcc: list[str] | None = None,
) -> dict:
    """SMTP로 HTML 이메일을 발송합니다.

    Args:
        to: 수신자 이메일 주소
        subject: 메일 제목
        body_html: HTML 본문
        cc: 참조 수신자 목록 (선택, 최대 5개)
        bcc: 숨은참조 수신자 목록 (선택, 최대 5개)

    Returns:
        {"ok": bool, "to": str, "subject": str} 또는 {"ok": False, "error": str}
    """
    return await send_mail_impl(to=to, subject=subject, body_html=body_html, cc=cc, bcc=bcc)
