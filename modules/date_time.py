import datetime

date = datetime.date(2026, 1, 2)
today = datetime.date.today()

time = datetime.time(12, 30, 0)
right_now = datetime.datetime.now()

right_now = right_now.strftime("%H:%M:%S %d-%m-%Y")

print(right_now)

target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 2)
current_datetime = datetime.datetime.now()

if target_datetime < current_datetime:
    print("Target date has passed")
else:
    print("Target date has NOT passed.")