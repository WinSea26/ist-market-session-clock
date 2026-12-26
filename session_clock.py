"""Show major market sessions in Indian Standard Time."""
from datetime import datetime, time
from zoneinfo import ZoneInfo

SESSIONS = [
    ("Tokyo", "Asia/Tokyo", time(9, 0), time(15, 0)),
    ("London", "Europe/London", time(8, 0), time(16, 30)),
    ("New York", "America/New_York", time(9, 30), time(16, 0)),
]
IST = ZoneInfo("Asia/Kolkata")

def session_status(now=None):
    now = now or datetime.now(IST)
    rows = []
    for name, tz_name, opens, closes in SESSIONS:
        tz = ZoneInfo(tz_name)
        local = now.astimezone(tz)
        is_open = local.weekday() < 5 and opens <= local.time() < closes
        open_ist = datetime.combine(local.date(), opens, tz).astimezone(IST)
        close_ist = datetime.combine(local.date(), closes, tz).astimezone(IST)
        rows.append((name, is_open, open_ist, close_ist))
    return rows

if __name__ == "__main__":
    print("Market sessions (IST)")
    for name, is_open, open_ist, close_ist in session_status():
        state = "OPEN" if is_open else "closed"
        print(f"{name:9} {state:6} {open_ist:%H:%M} - {close_ist:%H:%M} IST")
