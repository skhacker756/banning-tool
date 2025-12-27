#!/usr/bin/env python3
# WhatsApp Ban Tool - Complete Version

import re
import os
import sys
import time
import smtplib
import requests
from itertools import cycle
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    BLUE = '\033[94m'
    WHITE = '\033[97m'
    BLACK = '\033[90m'
    END = '\033[0m'
    BOLD = '\033[1m'

colors = {
    'R': Colors.RED + Colors.BOLD,
    'G': Colors.GREEN + Colors.BOLD,
    'Y': Colors.YELLOW + Colors.BOLD,
    'C': Colors.CYAN + Colors.BOLD,
    'W': Colors.WHITE + Colors.BOLD,
    'M': Colors.MAGENTA + Colors.BOLD,
    'B': Colors.BLUE + Colors.BOLD,
}

def inc(text, color='W', delay=0.01, end='\n'):
    color_code = colors.get(color, colors['W'])
    for char in text:
        print(color_code + char, end='', flush=True)
        time.sleep(delay)
    print(end, end='')

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def print_banner():
    clear_screen()
    print(f"\n{colors['B']} ██████▙  ▟█████▙ ████    ██ ")
    print(f"{colors['B']} ██    ██ ██   ██ ██ ██   ██ ")
    print(f"{colors['B']} ██████▍  ███████ ██  ██  ██ ")
    print(f"{colors['B']} ██    ██ ██   ██ ██   ██ ██ ")
    print(f"{colors['B']} ██████▛  ██   ██ ██    ████ \n")
    print(f" {colors['W']}[{colors['Y']} SK WhatsApp Banning Tool {colors['W']}]")
    print(f"{colors['R']}-" * 50)

def open_whatsapp():
    try:
        os.system('am start -a android.intent.action.VIEW -d "https://whatsapp.com/channel/0029VbByxwR8aKvTAsQxxK2P"')
    except:
        os.system('open https://whatsapp.com/channel/0029VbByxwR8aKvTAsQxxK2P' if os.name == 'darwin' else 'start https://whatsapp.com/channel/0029VbByxwR8aKvTAsQxxK2P')

def open_youtube():
    try:
        os.system('am start -a android.intent.action.VIEW -d "https://youtube.com/@awaiskvlehv"')
    except:
        os.system('open https://youtube.com/@awaiskvlehv' if os.name == 'darwin' else 'start https://youtube.com/@awaiskvlehv')

SUPPORT_EMAILS = [
    "support@support.whatsapp.com",
    "appeals@support.whatsapp.com",
    "android_web@support.whatsapp.com",
    "ios_web@support.whatsapp.com",
    "webclient_web@support.whatsapp.com",
    "1483635209301664@support.whatsapp.com",
    "support@whatsapp.com",
    "businesscomplaints@support.whatsapp.com",
    "help@whatsapp.com",
    "abuse@support.whatsapp.com",
    "security@support.whatsapp.com"
] * 11

GMAIL_ACCOUNTS = [
    {"email": "managerhimself032@gmail.com", "password": "inagtgypnpyweleu"},
    {"email": "arsheeqarsheeqq@gmail.com", "password": "pkkqfactxwkpvzgc"},
    {"email": "unknownhimself6@gmail.com", "password": "uupfjdufriwrdgop"},
    {"email": "cryptolord25ss@gmail.com", "password": "lczszqjxovvbuxco"},
    {"email": "himselfdev759@gmail.com", "password": "fpwncioanqohseix"},
]

ACCESS_TOKEN = "EAAJgi17vyDYBPTGf8m4LNp0xFdUozhBKS6PTnrElQdSZCIRZCnuLFmBigzRvB4ZCUI8EBNuNZCFZBfG5e11ehZBujToi9S6zYQ3HSmDZBPNQHZBFFrd3ntSZAl6lRZAOa86mOZCp60VaaCMhgUN6s68EEvYSEJXlaIk9iiB7xe1rlZBKbEVf7YiIADUZA0kHuO9nr0QZDZD"
PHONE_NUMBER_ID = "669101662914614"

account_cycle = cycle(GMAIL_ACCOUNTS)

reports = {
    "temp": {
        "subject": "Temporary Ban Request - Urgent",
        "body": """Dear WhatsApp Support Team,

I am writing to request a temporary ban on the following phone number: {number}

This account is violating WhatsApp's Terms of Service by:
1. Sending spam messages
2. Harassing other users
3. Engaging in fraudulent activities

Please investigate and apply appropriate temporary restrictions.

Thank you for your attention to this matter.

Sincerely,
Concerned User"""
    },
    "perma": {
        "subject": "Permanent Ban Request - Serious Violation",
        "body": """Dear WhatsApp Support Team,

I am requesting a PERMANENT BAN on phone number: {number}

This user is engaged in severe violations including:
- Cyberbullying and harassment
- Spreading malicious content
- Multiple ToS violations
- Scamming attempts
- Identity theft

This account poses a serious threat to the WhatsApp community and should be permanently removed.

Sincerely,
A Concerned User"""
    },
    "prem": {
        "subject": "Premium Ban Request - Critical",
        "body": """URGENT: Request for Premium Ban - Phone Number: {number}

Dear WhatsApp Security Team,

This account requires immediate premium-level ban due to:
• Mass spamming campaigns
• Phishing attempts
• Distribution of illegal content
• Botnet activity
• Financial fraud schemes

The user behind this number is a repeat offender who creates multiple accounts. Please implement maximum restrictions.

Regards,
Security Report"""
    }
}

def get_number():
    while True:
        clear_screen()
        print(f"\n\n    {colors['Y']}Input Phone Number (with country code, e.g., +12345678901): ")
        print(f"    {colors['C']}>> ", end='')
        number = input().strip()
        
        if not number:
            print(f"\n{colors['R']}  Number Can't Be Empty! Try Again")
            time.sleep(2)
            continue
        
        if not re.match(r'^\+?[1-9]\d{10,14}$', number.replace(" ", "")):
            print(f"\n{colors['R']}  Invalid Phone Number Format! Try Again")
            time.sleep(2)
            continue
        
        return number

def check_whatsapp_number(phone):
    clear_screen()
    print(f"\n{colors['C']}[*] Checking WhatsApp Status for: {phone}\n")
    
    url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/contacts"
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "blocking": "wait",
        "contacts": [phone],
        "force_check": True
    }
    
    try:
        print(f"{colors['Y']}[*] Sending request to WhatsApp API...")
        response = requests.post(url, headers=headers, json=payload, timeout=15)
        
        if response.status_code == 200:
            data = response.json()
            contacts = data.get("contacts", [])
            
            if contacts:
                for contact in contacts:
                    status = contact.get("status", "unknown")
                    wa_id = contact.get("wa_id", phone)
                    
                    if status == "valid":
                        print(f"{colors['G']}[✓] Number: {wa_id} is REGISTERED on WhatsApp")
                        return True
                    else:
                        print(f"{colors['R']}[✗] Number: {wa_id} is NOT REGISTERED on WhatsApp")
                        return False
            else:
                print(f"{colors['R']}[✗] Number is NOT REGISTERED on WhatsApp")
                return False
        else:
            print(f"{colors['R']}[✗] API Request Failed (Status: {response.status_code})")
            return None
            
    except Exception as e:
        print(f"{colors['R']}[✗] Error: {str(e)}")
        return None
    
    time.sleep(2)
    return None

def send_email(subject, body, report_type, max_emails=50):
    clear_screen()
    print(f"\n{colors['C']}[*] Starting Email Campaign...")
    print(f"{colors['Y']}[*] Report Type: {report_type.upper()}")
    print(f"{colors['Y']}[*] Target Emails: {len(SUPPORT_EMAILS[:max_emails])}\n")
    
    success = 0
    fail = 0
    total_emails = len(SUPPORT_EMAILS[:max_emails])
    
    account = next(account_cycle)
    your_email = account["email"]
    your_app_password = account["password"]
    
    print(f"{colors['C']}[*] Using Gmail Account: {your_email}")
    
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.ehlo()
        server.starttls()
        server.login(your_email, your_app_password)
        print(f"{colors['G']}[✓] SMTP Login Successful\n")
    except Exception as e:
        print(f"{colors['R']}[✗] SMTP Login Failed: {e}")
        return 0, total_emails
    
    print(f"{colors['B']}" + "[" + "-"*50 + "]")
    
    for i, email in enumerate(SUPPORT_EMAILS[:max_emails], 1):
        progress = int((i / total_emails) * 100)
        bars = int(progress / 2)
        
        print(f"\r{colors['C']}[{colors['G']}{'#'*bars}{colors['C']}{'-'*(50-bars)}{colors['C']}] {progress}%", end='', flush=True)
        
        try:
            msg = MIMEMultipart()
            msg['From'] = your_email
            msg['To'] = email
            msg['Subject'] = subject
            
            msg.attach(MIMEText(body, 'plain'))
            
            server.send_message(msg)
            success += 1
            time.sleep(0.3)
        except Exception as e:
            fail += 1
            time.sleep(0.3)
    
    try:
        server.quit()
    except:
        pass
    
    print(f"\n\n{colors['G']}[✓] Campaign Complete!")
    print(f"{colors['C']}[*] Success: {success} | Failed: {fail}")
    
    time.sleep(2)
    return success, fail

def send_whatsapp_report(number, report_type):
    clear_screen()
    print(f"\n{colors['C']}[*] Sending WhatsApp Report for: {number}")
    
    url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    
    message_template = ""
    if report_type == "temp":
        message_template = "🚨 TEMPORARY BAN REQUEST\n\nPhone: {number}\nReason: Spamming/Harassment\nAction: Temp Ban Required"
    elif report_type == "perma":
        message_template = "🚨 PERMANENT BAN REQUEST\n\nPhone: {number}\nReason: Severe Violations\nAction: Permanent Ban Required"
    else:
        message_template = "🚨 PREMIUM BAN REQUEST\n\nPhone: {number}\nReason: Critical Security Threat\nAction: Maximum Restrictions"
    
    payload = {
        "messaging_product": "whatsapp",
        "to": number,
        "type": "text",
        "text": {"body": message_template.format(number=number)}
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        
        if response.status_code == 200:
            print(f"{colors['G']}[✓] WhatsApp Report Sent Successfully")
            return True
        else:
            print(f"{colors['R']}[✗] WhatsApp Report Failed (Status: {response.status_code})")
            return False
    except Exception as e:
        print(f"{colors['R']}[✗] WhatsApp Error: {str(e)}")
        return False

def show_progress_animation():
    animations = ["|", "/", "-", "\\"]
    for i in range(20):
        print(f"\r{colors['C']}[*] Processing {animations[i % 4]}", end='', flush=True)
        time.sleep(0.1)

def ban_temp():
    number = get_number()
    
    clear_screen()
    print(f"\n{colors['C']}[*] Checking if number is on WhatsApp...")
    
    is_on_whatsapp = check_whatsapp_number(number)
    
    if is_on_whatsapp is None:
        print(f"\n{colors['Y']}[!] Skipping WhatsApp check due to error")
    elif not is_on_whatsapp:
        print(f"\n{colors['R']}[!] Number not on WhatsApp. Banning may not work.")
        print(f"{colors['Y']}[?] Continue anyway? (y/n): ", end='')
        if input().strip().lower() != 'y':
            return
    
    report = reports["temp"]
    subject = report["subject"]
    body = report["body"].format(number=number)
    
    show_progress_animation()
    
    print(f"\n\n{colors['C']}[*] Starting TEMPORARY Ban Campaign...")
    time.sleep(1)
    
    send_whatsapp_report(number, "temp")
    
    print(f"\n{colors['C']}[*] Sending emails to {len(SUPPORT_EMAILS)} support addresses...")
    time.sleep(1)
    
    success, fail = send_email(subject, body, "temp", 55)
    
    clear_screen()
    print(f"\n{colors['G']}" + "="*50)
    print(f"{colors['G']}[✓] TEMPORARY BAN CAMPAIGN COMPLETE")
    print(f"{colors['C']}[*] Target: {number}")
    print(f"{colors['C']}[*] Emails Sent: {success}")
    print(f"{colors['C']}[*] WhatsApp Report: Sent")
    print(f"{colors['G']}" + "="*50)
    
    time.sleep(3)

def ban_perma():
    number = get_number()
    
    clear_screen()
    print(f"\n{colors['C']}[*] Checking if number is on WhatsApp...")
    
    is_on_whatsapp = check_whatsapp_number(number)
    
    if is_on_whatsapp is None:
        print(f"\n{colors['Y']}[!] Skipping WhatsApp check due to error")
    elif not is_on_whatsapp:
        print(f"\n{colors['R']}[!] Number not on WhatsApp. Banning may not work.")
        print(f"{colors['Y']}[?] Continue anyway? (y/n): ", end='')
        if input().strip().lower() != 'y':
            return
    
    report = reports["perma"]
    subject = report["subject"]
    body = report["body"].format(number=number)
    
    show_progress_animation()
    
    print(f"\n\n{colors['C']}[*] Starting PERMANENT Ban Campaign...")
    time.sleep(1)
    
    send_whatsapp_report(number, "perma")
    
    print(f"\n{colors['C']}[*] Sending emails to {len(SUPPORT_EMAILS)} support addresses...")
    time.sleep(1)
    
    success, fail = send_email(subject, body, "perma", 110)
    
    clear_screen()
    print(f"\n{colors['R']}" + "="*50)
    print(f"{colors['R']}[✓] PERMANENT BAN CAMPAIGN COMPLETE")
    print(f"{colors['C']}[*] Target: {number}")
    print(f"{colors['C']}[*] Emails Sent: {success}")
    print(f"{colors['C']}[*] WhatsApp Report: Sent")
    print(f"{colors['R']}" + "="*50)
    
    time.sleep(3)

def ban_prem():
    number = get_number()
    
    clear_screen()
    print(f"\n{colors['C']}[*] Checking if number is on WhatsApp...")
    
    is_on_whatsapp = check_whatsapp_number(number)
    
    if is_on_whatsapp is None:
        print(f"\n{colors['Y']}[!] Skipping WhatsApp check due to error")
    elif not is_on_whatsapp:
        print(f"\n{colors['R']}[!] Number not on WhatsApp. Banning may not work.")
        print(f"{colors['Y']}[?] Continue anyway? (y/n): ", end='')
        if input().strip().lower() != 'y':
            return
    
    report = reports["prem"]
    subject = report["subject"]
    body = report["body"].format(number=number)
    
    show_progress_animation()
    
    print(f"\n\n{colors['C']}[*] Starting PREMIUM Ban Campaign...")
    time.sleep(1)
    
    send_whatsapp_report(number, "prem")
    
    print(f"\n{colors['C']}[*] Sending emails to ALL support addresses...")
    time.sleep(1)
    
    success, fail = send_email(subject, body, "prem", len(SUPPORT_EMAILS))
    
    clear_screen()
    print(f"\n{colors['M']}" + "="*50)
    print(f"{colors['M']}[✓] PREMIUM BAN CAMPAIGN COMPLETE")
    print(f"{colors['C']}[*] Target: {number}")
    print(f"{colors['C']}[*] Emails Sent: {success}")
    print(f"{colors['C']}[*] WhatsApp Report: Sent")
    print(f"{colors['M']}" + "="*50)
    
    time.sleep(3)

def main_menu():
    while True:
        print_banner()
        print(f"    {colors['W']}[{colors['C']}01{colors['W']}]  {colors['G']}Follow WhatsApp")
        print(f"    {colors['W']}[{colors['C']}02{colors['W']}]  {colors['G']}Subscribe YouTube")
        print(f"    {colors['W']}[{colors['C']}03{colors['W']}]  {colors['G']}Ban Temporary")
        print(f"    {colors['W']}[{colors['C']}04{colors['W']}]  {colors['G']}Ban Permanent (110 emails)")
        print(f"    {colors['W']}[{colors['C']}05{colors['W']}]  {colors['G']}Ban Premium")
        print(f"    {colors['W']}[{colors['C']}00{colors['W']}]  {colors['R']}Exit")
        
        print(f"\n{colors['R']}Enter Your Choice: >> ", end='')
        choice = input().strip().lower()
        
        if choice in ["1", "01"]:
            open_whatsapp()
            print(f"\n{colors['G']}[✓] Opening WhatsApp Channel...")
            time.sleep(2)
        elif choice in ["2", "02"]:
            open_youtube()
            print(f"\n{colors['G']}[✓] Opening YouTube Channel...")
            time.sleep(2)
        elif choice in ["3", "03"]:
            ban_temp()
        elif choice in ["4", "04"]:
            ban_perma()
        elif choice in ["5", "05"]:
            ban_prem()
        elif choice in ["0", "00"]:
            clear_screen()
            print(f"\n{colors['G']}[✓] Thank you for using our Tool!")
            print(f"{colors['C']}[*] Exiting...")
            time.sleep(2)
            sys.exit(0)
        else:
            print(f"\n{colors['R']}[✗] INVALID SELECTION!")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{colors['R']}[✗] Tool interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n{colors['R']}[✗] Unexpected error: {str(e)}")
        sys.exit(1)