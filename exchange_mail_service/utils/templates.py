def generate_template(name, reminder_type, expiry_date):
    return f"""
    <html>
        <body>
            <p>Dear {name},</p>
            <p>This is a reminder that your <b>{reminder_type}</b> will expire on <b>{expiry_date}</b>.</p>
            <p>Please take necessary action.</p>
            <br>
            <p>Regards,<br>Admin Team</p>
        </body>
    </html>
    """
