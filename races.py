# races.py
# ---------------------------------------------------------------
# Your race calendar. Updated December 3, 2026 from the
# "Surfski race calendar" Google Sheet.
#
# RULES FOR EDITING THIS FILE
# 1. Keep the list in DATE ORDER (earliest first). The app treats the
#    first future race in the list as your "next race".
# 2. Dates must look exactly like "April 3, 2027" (full month name).
# 3. Races that have already passed are skipped automatically
#    (main.py does the filtering).
# 4. Races with no confirmed date are left out on purpose.
#    Add them back once the date is announced.
# 5. TNRL is NOT listed here. main.py handles it with the
#    Tuesday-night banner (runs from DST start to DST end).
# ---------------------------------------------------------------

UPCOMING_RACES = [
    {
        "name": "Off-Season Sizzle Series #1",
        "location": "Stuart, FL",
        "date": "December 13, 2026",
        "distance": "distance not listed",
    },
    {
        "name": "Off-Season Sizzle Series #2",
        "location": "Stuart, FL",
        "date": "December 27, 2026",
        "distance": "distance not listed",
    },
    {
        "name": "Off-Season Sizzle Series #3",
        "location": "Stuart, FL",
        "date": "January 10, 2027",
        "distance": "distance not listed",
    },
    {
        "name": "Off-Season Sizzle Series #4",
        "location": "Stuart, FL",
        "date": "January 24, 2027",
        "distance": "distance not listed",
    },
    {
        "name": "Off-Season Sizzle Series #5",
        "location": "Stuart, FL",
        "date": "February 7, 2027",
        "distance": "distance not listed",
    },
    {
        "name": "Off-Season Sizzle Series #6",
        "location": "Stuart, FL",
        "date": "February 21, 2027",
        "distance": "distance not listed",
    },
    {
        "name": "Treasure Coast",
        "location": "Fort Pierce, FL",
        "date": "March 6, 2027",
        "distance": "10 kilometers",
    },
    {
        "name": "Jupiter All Craft Classic",
        "location": "Jupiter, FL",
        "date": "April 3, 2027",
        "distance": "7 miles",
    },
    {
        "name": "Black Belt",
        "location": "Miami Rowing Club, Miami, FL",
        "date": "April 17, 2027",
        "distance": "12 miles",
    },
    {
        "name": "Skyway Outrigger Challenge",
        "location": "St. Petersburg, FL",
        "date": "April 25, 2027",
        "distance": "8 miles",
    },
    {
        "name": "Dania Beach race (unconfirmed)",
        "location": "Dania Beach, FL",
        "date": "May 15, 2027",
        "distance": "10 miles",
    },
    {
        "name": "Nish",
        "location": "Miami, FL",
        "date": "November 7, 2027",
        "distance": "8 miles",
    },
]

