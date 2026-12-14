# hello_safety.py
# Week 1 of my Python for Field Safety plan: my first program.
# It prints a toolbox-talk reminder for today.
# This is a training aid. It does not replace a qualified person or the site safety plan.

import datetime

# One topic for each day of the week, Monday first.
# Each line is (topic, reminder). You'll learn how lists work in week 7.
topics = [
    ("PPE check", "Hard hat, glasses, gloves and boots on and in good shape before work starts."),
    ("Line of fire", "Never stand under a suspended load or between a moving machine and a fixed object."),
    ("Slips, trips and falls", "Watch for ice, mud and cords. Keep three points of contact on ladders and steps."),
    ("Cold stress", "Dress in layers, keep spare dry gloves and socks, and take warm-up breaks."),
    ("Electrical safety", "Treat every line as energized until it is tested and grounded."),
    ("Housekeeping", "A clean work area is a safe work area. Put tools and materials away."),
    ("Rest and fatigue", "Tired crews make mistakes. Rest up for the week ahead."),
]

today = datetime.date.today()
topic, reminder = topics[today.weekday()]

print("=" * 50)
print("Hello, safety! Daily toolbox talk")
print("Date:", today.strftime("%A, %B %d, %Y"))
print("=" * 50)
print("Topic:", topic)
print(reminder)
print()
print("Everyone on this crew has stop-work authority. Use it.")