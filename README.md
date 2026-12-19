# Unit Converter

A command-line program that converts length, weight and temperature from a menu, shows every result to two decimal places, and handles wrong input without crashing.

**Built for:** Workora Python Development, Task 1 (Command-Line Unit Converter)

![The tool running in a terminal](screenshot.png)

## What it does

- 14 conversions in three groups: length, weight and temperature
- One function for each conversion, using exact factors
- Refuses temperatures below absolute zero
- Reads amounts with spaces, minus signs and commas (1,500 and 1,00,000 both work)
- Shows each result to two decimal places
- Wrong menu choices, empty answers and words never crash it; 0 or q quits

## Run it

1. Install Python 3.10 or newer.
2. Start the menu: `python converter.py`.
3. Make the sample run below: `python converter.py --replay data/sample-session.txt`.
4. Run the checks: `python check.py`.

## How I checked it

- `python check.py` runs the checks that came with the task.
- WRITE ONE OR TWO LINES ON WHAT ELSE YOU TESTED BY HAND.

## Sample run

PASTE THE OUTPUT OF python converter.py --replay data/sample-session.txt HERE, BETWEEN TWO LINES OF THREE BACKTICKS SO GITHUB KEEPS THE SPACING.

## What this project taught me

WRITE TWO OR THREE SENTENCES IN YOUR OWN WORDS: WHAT WAS NEW, WHAT WAS HARD, WHAT YOU WOULD DO NEXT.
