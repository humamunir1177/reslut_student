from reportlab.pdfgen import canvas
from io import BytesIO


def generate_pdf(student, results):
    buffer = BytesIO()
    p = canvas.Canvas(buffer)

    p.drawString(200, 800, "Student Report Card")
    p.drawString(100, 760, f"Name: {student.user.username}")
    p.drawString(100, 740, f"Roll No: {student.roll_no}")

    y = 700
    for r in results:
        p.drawString(100, y, f"{r.subject.name} : {r.marks}")
        y -= 25
    p.save()
    buffer.seek(0)
    return buffer