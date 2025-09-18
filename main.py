import pywhatkit as kit
import time
import os

numbers = [
    "number_goes_here"
]

print(f"📌 Total numbers: {len(numbers)}")

message = "message to send here"

sent_file = "sent_numbers.txt"
failed_file = "failed_numbers.txt"


if os.path.exists(sent_file):
    with open(sent_file, "r") as f:
        sent_numbers = set(line.strip() for line in f.readlines())
else:
    sent_numbers = set()

minute_offset = 3

try:
    for index, num in enumerate(numbers):
        if num in sent_numbers:
            print(f"⏭️ Skipping {num}, already sent before.")
            continue

        try:
            now = time.localtime()
            hour = now.tm_hour
            minute = now.tm_min + minute_offset + index * 1  # 1-min gap


            if minute >= 60:
                hour += minute // 60
                minute = minute % 60

            # wait_time
            kit.sendwhatmsg(num, message, hour, minute, wait_time=20, tab_close=True)
            print(f"✅ Message scheduled for {num} at {hour}:{minute:02d}")

            # Save number to sent file
            with open(sent_file, "a") as f:
                f.write(num + "\n")

        except Exception as e:
            print(f"❌ Could not send to {num}. Error: {e}")

            # Save number to failed file
            with open(failed_file, "a") as f:
                f.write(num + "\n")

            continue
except KeyboardInterrupt:
    print("\n\n🛑 byee...")