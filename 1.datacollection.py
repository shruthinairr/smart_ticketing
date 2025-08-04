import pandas as pd
import random

data = [
    ("App crashes after login.", "Bug", "UX"),
    ("App is down for everyone.", "Outage", "Infra"),
    ("Can I carry over my leaves to next year?", "Query", "HR"),
    ("Can I get a second monitor?", "Request", "Hardware"),
    ("Cannot access the DB dashboard.", "Access", "Infra"),
    ("Email access is not working.", "Access", "Infra"),
    ("I can't connect to VPN.", "Access", "Infra"),
    ("I lost access to shared drive.", "Access", "Infra"),
    ("I need access to Microsoft Visio.", "Access", "Software"),
    ("I'm getting a 500 error when I save changes.", "Bug", "Backend"),
    ("Internet is down in 5th floor.", "Outage", "Infra"),
    ("Is there a WFH policy update?", "Query", "HR"),
    ("Login form is broken.", "Bug", "Frontend"),
    ("Need a new keyboard.", "Request", "Hardware"),
    ("Need access to the new dashboard.", "Access", "Product"),
    ("Please install Zoom on my laptop.", "Request", "Software"),
    ("Submit button not working.", "Bug", "Frontend"),
    ("System performance is very slow today.", "Outage", "Infra"),
    ("What are the official holidays this year?", "Query", "HR"),
    ("Where can I check my payslips?", "Query", "HR"),
    ("Need password reset urgently!", "Access", "Infra")
]

title_templates = {
    "App crashes after login.": [
        "Bug - App crashes after login",
        "Bug - Crash occurs on login",
        "Bug - App crashes when user logs in",
        "Bug - Login causes app to crash",
        "Bug - Crash after user login"
    ],
    "I'm getting a 500 error when I save changes.": [
        "Bug - 500 error on save",
        "Bug - Server error when saving",
        "Bug - Error 500 encountered",
        "Bug - Cannot save due to error 500"
    ],
    "Login form is broken.": [
        "Bug - Login form broken",
        "Bug - Cannot login, form broken",
        "Bug - Login page malfunctioning",
        "Bug - Login form not responding"
    ],
    "App is down for everyone.": [
        "Outage - App down for all users",
        "Outage - Application unavailable",
        "Outage - Service outage affecting all users",
        "Outage - App not accessible",
        "Outage - Application is down"
    ],
    "Internet is down in 5th floor.": [
        "Outage - Internet down on 5th floor",
        "Outage - Network outage 5th floor",
        "Outage - No internet on floor 5",
        "Outage - 5th floor connectivity issues"
    ],
    "Can I carry over my leaves to next year?": [
        "Query - Leave carryover policy",
        "Query - Carry over leaves to next year",
        "Query - Leave balance transfer question",
        "Query - Leave policy clarification",
        "Query - Question about leave carryover"
    ],
    "Is there a WFH policy update?": [
        "Query - WFH policy update",
        "Query - Work from home policy question",
        "Query - Remote work policy clarification"
    ],
    "What are the official holidays this year?": [
        "Query - Official holidays for the year",
        "Query - Holiday calendar 2025",
        "Query - Yearly holidays info"
    ],
    "Where can I check my payslips?": [
        "Query - Payslip access",
        "Query - How to view payslips",
        "Query - Payslip portal question"
    ],
    "Can I get a second monitor?": [
        "Request - Second monitor needed",
        "Request - Additional monitor request",
        "Request - Need extra monitor",
        "Request - Request for second display",
        "Request - Asking for additional monitor"
    ],
    "Need a new keyboard.": [
        "Request - New keyboard request",
        "Request - Keyboard replacement needed",
        "Request - Need a new keyboard"
    ],
    "Please install Zoom on my laptop.": [
        "Request - Zoom installation request",
        "Request - Need Zoom on laptop",
        "Request - Software install: Zoom"
    ],
    "Cannot access the DB dashboard.": [
        "Access - Cannot access DB dashboard",
        "Access - DB dashboard access issue",
        "Access - Unable to access database dashboard"
    ],
    "Email access is not working.": [
        "Access - Email access problem",
        "Access - Cannot access email",
        "Access - Email login failure"
    ],
    "I can't connect to VPN.": [
        "Access - VPN connection failure",
        "Access - Unable to connect to VPN",
        "Access - VPN access problem"
    ],
    "I lost access to shared drive.": [
        "Access - Lost shared drive access",
        "Access - Cannot access shared drive",
        "Access - Shared drive access revoked"
    ],
    "I need access to Microsoft Visio.": [
        "Access - Request Microsoft Visio access",
        "Access - Need Visio license",
        "Access - Microsoft Visio access request"
    ],
    "Need password reset urgently!": [
        "Access - Password reset request",
        "Access - Urgent password reset needed",
        "Access - Reset password urgently"
    ]
}

def random_status():
    return random.choices(["Open", "In Progress", "Closed", "Resolved"], weights=[0.4, 0.3, 0.2, 0.1])[0]

def random_priority():
    return random.choice(["High", "Medium", "Low"])

def generate_description(user_input):
    tones = [
        f"{user_input}",
        f"URGENT!! {user_input}",
        f"I'm stuck, {user_input}",
        f"Hey IT, {user_input.lower()} Please fix this asap!",
        f"Can't work like this – {user_input}",
        f"Please help – {user_input}"
    ]
    return random.choice(tones)

def generate_title(category, user_input):
    templates = title_templates.get(user_input, [f"{category} - {user_input[:40]}"])
    return random.choice(templates)

tickets = []
ticket_id = 1000
for user_input, category, theme in data:
    count = random.randint(20, 45)
    for _ in range(count):
        tickets.append({
            "ticket_id": ticket_id,
            "title": generate_title(category, user_input),
            "description": generate_description(user_input),
            "category": category,
            "theme": theme,
            "priority": random_priority(),
            "status": random_status()
        })
        ticket_id += 1

df = pd.DataFrame(tickets)
df.to_csv("sample_ticket.csv", index=False)
print(" CSV saved as 'sample_ticket.csv'")
