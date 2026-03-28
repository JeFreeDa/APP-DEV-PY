from datetime import datetime

today = datetime.now()
target = datetime(2026, 4, 22)

diff = target - today

print("D-Day:", diff.days, "일")