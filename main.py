import os

# Seven-Day Desk-Break Plan: one gentle, equipment-free routine per day,
# each 5 minutes or less, done at the desk (seated or standing, no floor
# work). Each day pairs a small stretch set with a slow breathing reset.

PLAN = "\n".join([
    "SEVEN-DAY DESK-BREAK PLAN: 5 min a day, no equipment, at your desk.",
    "MON 9:30 AM - Eyes & neck: look 20 ft away for 20 sec, x3. Tilt right ear to shoulder, hold 10 sec, then left, x2 each. Breathe 4 in, 6 out, x4.",
    "TUE 11 AM - Shoulders: roll back x10, forward x10. Squeeze shoulder blades, hold 5 sec, x5. Breathe 4 in, 6 out, x4.",
    "WED 2 PM - Back: sit tall, arch upper back gently, hold 5 sec, x5. Stand, arms overhead, hold 10 sec, x2. Breathe 4 in, 6 out, x4.",
    "THU 10 AM - Wrists: arm out, palm up, pull fingers back gently, hold 10 sec each. Fist, then spread fingers, x10. Breathe 4 in, 6 out, x4.",
    "FRI 3 PM - Posture: sit tall, chin tucked, hold 10 sec, x3. Stand, rise on toes, hold 3 sec, x8. Breathe 4 in, 6 out, x4.",
    "SAT 10 AM - Reset: one favourite move from each day, 30 sec each. Look far away 20 sec. Breathe 4 in, 6 out, x6.",
    "SUN - Rest: one slow stretch of your choice, 2 min. Breathe 4 in, 6 out, x4. Start again Monday.",
])


def main():
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(PLAN) <= 1000, "plan text out of range"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
