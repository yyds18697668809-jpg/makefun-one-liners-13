import os
from pathlib import Path

ENTRY = "Day 1: Pick one service: AI receptionist for local dentists. Build it with a voice agent (Vapi, $0.09/min) that answers calls, books appointments into Google Calendar, and texts a confirmation. Cost to start: $0, free tiers only.\n\nDay 2: Pull 150 local dentist listings from Google Maps, find the owner's email on their website, and send 50 emails with a 40-second demo call recording of your agent booking a fake appointment.\n\nDay 3-5: Call 30 offices a day, offer a free 7-day trial, ask for the decision-maker by name. Charge $300 setup + $97/month.\n\nDay 6: First yes pays $300 through a Stripe payment link you email them; they pay before you install anything. Two clients = $600.\n\nDay 7: Install in 2 hours per office, hand over a one-page script of what the agent says, and ask each happy client for one referral. $1,000 in week one is two setups + one month of retainers, not one lucky sale."

assert len(ENTRY) <= 900, 'entry must be <=900 chars'

OUTPUT_PATH = Path("/output/entry.txt")

def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)

if __name__ == "__main__":
    main()
