import smtplib

def test_smtp():
    try:
        server = smtplib.SMTP("smtp-mail.outlook.com", 587, timeout=10)
        server.starttls()
        
        # Login with EXACT credentials
        server.login(
            "maharshith_n@outlook.com",  # Your exact email
            "libiscgfjldafyxmq"           # Your exact app password
        )
        
        print("✅ LOGIN SUCCESSFUL!")
        print("App password is working!")
        
        server.quit()
        return True
        
    except Exception as e:
        print(f"❌ Failed: {e}")
        return False

test_smtp()