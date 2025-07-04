import smtplib
from email.message import EmailMessage

EMAIL = "15332694187@163.com"
APP_PASSWORD = "CHhdj35jxhSRGM44"

msg = EmailMessage()
msg.set_content("这是一封来自 Python 的测试邮件")
msg["Subject"] = "自动化测试"
msg["From"] = EMAIL
msg["To"] = "15332694187@163.com"

with smtplib.SMTP_SSL("smtp.163.com", 465) as smtp:
    smtp.login(EMAIL, APP_PASSWORD)
    smtp.send_message(msg)

print("✅ 邮件发送成功")
