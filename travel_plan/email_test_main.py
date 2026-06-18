from pathlib import Path

from travel_plan.email_sender import send_email_with_attachment


def main():
    test_file = Path("test_email_attachment.html")

    test_file.write_text(
        """
<html>
<body>
    <h1>SendGrid Test</h1>
    <p>If you receive this email, SendGrid works.</p>
</body>
</html>
""",
        encoding="utf-8",
    )

    send_email_with_attachment(
        to_email="yingjia.liu.770@outlook.com",
        subject="SendGrid Test Email",
        body="""
<h2>SendGrid test</h2>
<p>This is a test email from your Travel Planner.</p>
<p>The HTML file is attached.</p>
""",
        attachment_path=str(test_file),
    )

    print("Test email sent.")


if __name__ == "__main__":
    main()