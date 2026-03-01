from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO

def generate_session_pdf(session_id: str, history: list[dict]) -> bytes:
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 40
    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, f"Conversation Session: {session_id}")

    y -= 30
    c.setFont("Helvetica", 10)

    for msg in history:
        role = msg.get("role", "unknown").upper()
        content = msg.get("message", "")

        for line in content.split("\n"):
            if y < 50:
                c.showPage()
                c.setFont("Helvetica", 10)
                y = height - 40

            c.drawString(40, y, f"{role}: {line}")
            y -= 14

        y -= 10

    c.save()
    buffer.seek(0)
    return buffer.read()