"""menu.py: the menu, reading what the user types, and showing the results.

Done for you: show_menu() prints the menu from the CONVERSIONS table.
Yours: TODO 3 to TODO 6. Run "python check.py" after each one.

run() does not call input() and print() by name: it gets them as ask and say. The real program passes
input and print; check.py passes stand-ins that type answers and collect the lines, which is how a program
that talks to a person can still be tested automatically.
"""
from __future__ import annotations

import math

import re

from conversions import CONVERSIONS

QUIT_WORDS = {'0', 'q', 'quit', 'exit'}
PROMPT = 'Choose a conversion (0 to quit): '


def show_menu(say=print):
    """Print the menu: one column for each group (Length, Weight, Temperature). Done for you."""
    groups: dict[str, list[str]] = {}
    for number, (group, unit_from, unit_to, _) in enumerate(CONVERSIONS, 1):
        groups.setdefault(group, []).append(f'{number:>3}  {unit_from} to {unit_to}')
    width = max(len(line) for lines in groups.values() for line in lines) + 3
    columns = list(groups.items())
    say('Unit converter: choose a number, then type the amount.')
    say(''.join(f'  {group:<{width - 2}}' for group, _ in columns).rstrip())
    for row in range(max(len(lines) for _, lines in columns)):
        cells = [lines[row] if row < len(lines) else '' for _, lines in columns]
        say(''.join(f'{cell:<{width}}' for cell in cells).rstrip())
    say('  0  quit')


# ------------------------------------------------------------------------------ TODO 3: the menu choice

def read_choice(text: str) -> int | None:
    cleaned = text.strip().lower()

    if cleaned in QUIT_WORDS:
        return None

    if not cleaned:
        raise ValueError(
            "Please enter a menu number from 0 to 14, or q to quit."
        )

    if not cleaned.isdecimal():
        raise ValueError(
            "Please use digits only: choose a number from 0 to 14, or q to quit."
        )

    choice = int(cleaned)

    if choice < 1 or choice > len(CONVERSIONS):
        raise ValueError(
            f"There is no option {choice}: choose a number from 0 to {len(CONVERSIONS)}."
        )

    return choice





# ------------------------------------------------------------------------------ TODO 4: the amount

def read_number(text: str) -> float:
    cleaned = text.strip()

    pattern = r'-?(?:\d+(?:,\d+)*(?:\.\d*)?|\.\d+)'

    if not re.fullmatch(pattern, cleaned):
        raise ValueError(
            "Please enter a valid number, such as 12, 12.5, -40 or 1,500."
        )

    number = float(cleaned.replace(",", ""))

    if not math.isfinite(number):
        raise ValueError(
            "Please enter a finite number, not infinity or NaN."
        )

    return number



# ------------------------------------------------------------------------------ TODO 5: the result line

def format_result(amount: float, unit_from: str, result: float, unit_to: str) -> str:
    result_text = f"{result:.2f}"

    if result_text == "-0.00":
        result_text = "0.00"

    return f"{amount:.2f} {unit_from} = {result_text} {unit_to}"



# ------------------------------------------------------------------------------ TODO 6: the menu loop

def run(ask, say) -> int:
    count = 0

    show_menu(say)

    while True:
        try:
            choice_text = ask(PROMPT)
        except (EOFError, KeyboardInterrupt):
            break

        try:
            choice = read_choice(choice_text)
        except ValueError as err:
            say(str(err))
            continue

        if choice is None:
            break

        group, unit_from, unit_to, convert = CONVERSIONS[choice - 1]

        try:
            amount_text = ask(f"Enter amount in {unit_from}: ")
        except (EOFError, KeyboardInterrupt):
            break

        try:
            amount = read_number(amount_text)
            result = convert(amount)

        except ValueError as err:
            say(str(err))
            continue

        say(format_result(amount, unit_from, result, unit_to))
        count += 1

    return count

