"""check.py: checks your code the way a reviewer would.

    python check.py

Each line says PASS or FAIL, and a FAIL line says what came back instead. It loads your files fresh every
time, so run it after each TODO. Checks that write files work in a temporary copy of the practice data,
so your own files stay as they are. You do not need to change this file.
"""
from __future__ import annotations

import builtins
import contextlib
import getpass
import importlib
import io
import os
import re
import shutil
import sys
import tempfile
import threading
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True          # no __pycache__ folders from the checks
OUT = sys.stdout                         # the terminal: your code's own prints are hidden during a check
LIMIT = 30                               # seconds one check may take
CHECKS: list[tuple[str, object]] = []
results: list[bool] = []


def no_typing(*args, **kwargs):
    raise EOFError('check.py cannot type into input() or getpass(): call them only inside main()')


builtins.input = no_typing
getpass.getpass = no_typing


class Skip(Exception):
    pass


class TooSlow(Exception):
    """A check ran past LIMIT (not Python's TimeoutError, which your own code may raise)."""


def check(name: str):
    """Register a check. Checks run in the order they are written."""
    def register(fn):
        CHECKS.append((name, fn))
        return fn
    return register


def expect(condition, message: str):
    if not condition:
        raise AssertionError(message)


def needs(value, what: str):
    if value is None:
        raise Skip(f'skipped: {what} did not work, so this cannot be tested yet')
    return value


def load(name: str):
    """Import one of your files fresh, so every check sees your latest code."""
    for loaded in [m for m in sys.modules if m == name or m.startswith(name + '.')]:
        del sys.modules[loaded]
    importlib.invalidate_caches()
    return importlib.import_module(name)


def workdir() -> Path:
    """A fresh temporary folder with a copy of data/, for checks that write files."""
    folder = Path(tempfile.mkdtemp(prefix='check-'))
    if (HERE / 'data').is_dir():
        shutil.copytree(HERE / 'data', folder / 'data')
    return folder


def short(value, size: int = 70) -> str:
    text = repr(value)
    return text if len(text) <= size else text[:size - 3] + '...'


def not_installed(err: BaseException) -> bool:
    """True when err is a missing package that requirements.txt lists (so pip install is the fix)."""
    path = HERE / 'requirements.txt'
    if not isinstance(err, ModuleNotFoundError) or not err.name or not path.exists():
        return False
    listed = {re.split(r'[<>=!~;\[\s]', line.strip(), maxsplit=1)[0].lower().replace('-', '_')
              for line in path.read_text(encoding='utf-8').splitlines() if line.strip() and line[0] != '#'}
    return err.name.split('.')[0].lower() in listed


def explain(err: BaseException) -> str:
    if isinstance(err, NotImplementedError):
        return f'not written yet: {err}' if str(err) else 'not written yet'
    if isinstance(err, (AssertionError, Skip, TooSlow)):
        return str(err)
    if not_installed(err):
        return f'{err}: turn on .venv, then run pip install -r requirements.txt'
    if isinstance(err, SyntaxError) and err.filename:
        return f'SyntaxError: {err.msg} ({Path(err.filename).name}, line {err.lineno})'
    frames = [f for f in traceback.extract_tb(err.__traceback__)
              if Path(f.filename).resolve().parent == HERE and Path(f.filename).name != 'check.py']
    where = f' ({Path(frames[-1].filename).name}, line {frames[-1].lineno})' if frames else ''
    return f'{type(err).__name__}: {err}{where}'


def run_one(fn) -> BaseException | None:
    """Run one check with a time limit."""
    outcome: list[BaseException | None] = []

    def target():
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                fn()
            outcome.append(None)
        except BaseException as err:  # noqa: BLE001  (a check reports every kind of error)
            outcome.append(err)

    worker = threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(LIMIT)
    if worker.is_alive():
        return TooSlow(f'still running after {LIMIT} seconds: look for a loop that never ends')
    return outcome[0]


def say(text: str = ''):
    OUT.write(text + '\n')


# ---------------------------------------------------------------- the checks for this task
# The checks for Task 1: the unit converter. Each one calls your functions with numbers whose answers are
# worked out in the guide, or runs the menu with typed answers and reads what it shows.
import math


def c():
    return load('conversions')


def m():
    return load('menu')


def close(got, want, places=6):
    return isinstance(got, (int, float)) and math.isclose(got, want, rel_tol=0, abs_tol=10 ** -places)


def session(answers, ask_error=None):
    """Run menu.run() with typed answers; return (what it returned, every line it showed)."""
    lines, queue = [], list(answers)

    def ask(prompt):
        lines.append(prompt)
        if not queue:
            raise ask_error or EOFError
        return queue.pop(0)

    done = m().run(ask, lambda text='': lines.extend(str(text).split('\n')))
    return done, lines


@check('The menu lists all 14 conversions in three groups (done for you)')
def _():
    lines = []
    m().show_menu(lambda text='': lines.append(str(text)))
    text = '\n'.join(lines)
    for word in ('Length', 'Weight', 'Temperature', 'km to miles', 'Kelvin to Celsius', '14', '0  quit'):
        expect(word in text, f'the menu should show {word!r}')


@check('km_to_miles(): 1 km is 0.621371 miles (the worked example, done for you)')
def _():
    expect(close(c().km_to_miles(1), 0.621371), f'km_to_miles(1) gave {short(c().km_to_miles(1))}')


@check('TODO 1: miles, metres, feet, centimetres and inches')
def _():
    conv = c()
    for name, given, want in [('miles_to_km', 1, 1.609344), ('miles_to_km', 26.2, 42.164813),
                              ('metres_to_feet', 1, 3.280840), ('feet_to_metres', 10, 3.048),
                              ('cm_to_inches', 2.54, 1.0), ('inches_to_cm', 12, 30.48)]:
        got = getattr(conv, name)(given)
        expect(close(got, want), f'{name}({given}) should be {want}, got {short(got)}')


@check('TODO 1: kilograms, pounds, grams and ounces')
def _():
    conv = c()
    for name, given, want in [('kg_to_pounds', 1, 2.204623), ('pounds_to_kg', 1, 0.45359237),
                              ('grams_to_ounces', 28.349523125, 1.0), ('ounces_to_grams', 16, 453.59237)]:
        got = getattr(conv, name)(given)
        expect(close(got, want), f'{name}({given}) should be {want}, got {short(got)}')


@check('TODO 1: converting there and back again gives the number you started with')
def _():
    conv = c()
    pairs = [('km_to_miles', 'miles_to_km'), ('metres_to_feet', 'feet_to_metres'), ('cm_to_inches', 'inches_to_cm'),
             ('kg_to_pounds', 'pounds_to_kg'), ('grams_to_ounces', 'ounces_to_grams')]
    for there, back in pairs:
        for x in (0, 1, 2.5, 1234.5, -3):
            got = getattr(conv, back)(getattr(conv, there)(x))
            expect(close(got, x, 9), f'{back}({there}({x})) should give {x} again, got {short(got)}')


@check('TODO 2: Celsius and Fahrenheit (32 F is freezing, 212 F is boiling)')
def _():
    conv = c()
    for name, given, want in [('celsius_to_fahrenheit', 0, 32), ('celsius_to_fahrenheit', 100, 212),
                              ('celsius_to_fahrenheit', -40, -40), ('celsius_to_fahrenheit', 37, 98.6),
                              ('fahrenheit_to_celsius', 212, 100), ('fahrenheit_to_celsius', 98.6, 37),
                              ('fahrenheit_to_celsius', -459.67, -273.15)]:
        got = getattr(conv, name)(given)
        expect(close(got, want), f'{name}({given}) should be {want}, got {short(got)}')


@check('TODO 2: Celsius and Kelvin (0 Celsius is 273.15 Kelvin)')
def _():
    conv = c()
    for name, given, want in [('celsius_to_kelvin', 0, 273.15), ('celsius_to_kelvin', -273.15, 0),
                              ('kelvin_to_celsius', 0, -273.15), ('kelvin_to_celsius', 300, 26.85)]:
        got = getattr(conv, name)(given)
        expect(close(got, want), f'{name}({given}) should be {want}, got {short(got)}')


@check('TODO 2: a temperature below absolute zero raises ValueError that says so')
def _():
    conv = c()
    for name, given in [('celsius_to_fahrenheit', -300), ('fahrenheit_to_celsius', -500),
                        ('celsius_to_kelvin', -274), ('kelvin_to_celsius', -1)]:
        try:
            got = getattr(conv, name)(given)
        except ValueError as err:
            expect('absolute zero' in str(err), f'{name}({given}): the message should mention absolute zero, '
                   f'got {str(err)!r}')
        else:
            raise AssertionError(f'{name}({given}) should raise ValueError, but returned {short(got)}')


@check('TODO 3: read_choice() turns the menu answer into a number, or None to quit')
def _():
    menu = m()
    for text, want in [('1', 1), (' 14 ', 14), ('7\n', 7), ('0', None), ('q', None), ('Quit', None),
                       (' EXIT ', None)]:
        got = menu.read_choice(text)
        expect(got == want, f'read_choice({text!r}) should give {want!r}, got {short(got)}')


@check('TODO 3: read_choice() refuses anything that is not a menu number, and says the range')
def _():
    menu = m()
    for text in ('', '   ', '15', '-1', 'abc', '2.5', 'one'):
        try:
            got = menu.read_choice(text)
        except ValueError as err:
            expect('14' in str(err), f'read_choice({text!r}): the message should say the range 0 to 14, got '
                   f'{str(err)!r}')
        else:
            raise AssertionError(f'read_choice({text!r}) should raise ValueError, but returned {short(got)}')


@check('TODO 4: read_number() reads amounts, with spaces, minus signs and commas between digits')
def _():
    menu = m()
    for text, want in [('12', 12.0), (' 12.5 ', 12.5), ('-40', -40.0), ('0.5', 0.5), ('.5', 0.5),
                       ('1,500', 1500.0), ('1,00,000', 100000.0)]:
        got = menu.read_number(text)
        expect(close(got, want) and isinstance(got, float), f'read_number({text!r}) should give {want}, got '
               f'{short(got)}')


@check('TODO 4: read_number() refuses empty input, words, nan and infinity')
def _():
    menu = m()
    for text in ('', '   ', 'ten', '12kg', 'nan', 'inf', '1e999'):
        try:
            got = menu.read_number(text)
        except ValueError as err:
            expect(len(str(err)) > 10 and 'could not convert' not in str(err),
                   f'read_number({text!r}): write your own message, got {str(err)!r}')
        else:
            raise AssertionError(f'read_number({text!r}) should raise ValueError, but returned {short(got)}')


@check('TODO 5: format_result() shows both numbers to two decimal places, and never -0.00')
def _():
    menu = m()
    for args, want in [((10, 'km', 6.2137119, 'miles'), '10.00 km = 6.21 miles'),
                       ((37, 'Celsius', 98.6, 'Fahrenheit'), '37.00 Celsius = 98.60 Fahrenheit'),
                       ((31.999, 'Fahrenheit', -0.000556, 'Celsius'), '32.00 Fahrenheit = 0.00 Celsius'),
                       ((1500, 'm', 4921.259843, 'feet'), '1500.00 m = 4921.26 feet')]:
        got = menu.format_result(*args)
        expect(got == want, f'format_result{args} should give {want!r}, got {short(got)}')


@check('TODO 6: run() shows the menu, converts, and counts the conversions')
def _():
    done, lines = session(['1', '21.1', '11', '37', '0'])
    text = '\n'.join(lines)
    expect('Unit converter' in text, 'run() should show the menu first (call show_menu(say))')
    expect('21.10 km = 13.11 miles' in text, f'choice 1 with 21.1 should show "21.10 km = 13.11 miles"; it '
           f'showed: {short(lines[-6:], 200)}')
    expect('37.00 Celsius = 98.60 Fahrenheit' in text, 'choice 11 with 37 should show 37.00 Celsius = 98.60 '
           'Fahrenheit')
    expect(done == 2, f'run() should return 2 (two conversions), got {short(done)}')


@check('TODO 6: wrong input shows a message and the menu carries on')
def _():
    answers = ['abc', '', '99', '5', '', '5', '12cm', '14', '-5', '3', '1,500', 'q']
    done, lines = session(answers)
    expect(done == 1, f'only 1,500 m should be converted; run() returned {short(done)}')
    expect('1500.00 m = 4921.26 feet' in '\n'.join(lines), 'after the wrong answers, 1,500 m should still be '
           'converted to 4921.26 feet')
    asked = sum(1 for line in lines if line.startswith('Choose'))
    expect(asked == 8, f'every wrong answer should lead back to the menu question: expected it 8 times, '
           f'saw it {asked} times')


@check('TODO 6: run() stops cleanly when the input ends or Ctrl + C is pressed')
def _():
    done, _ = session(['1', '5'])
    expect(done == 1, f'when the input ends (EOFError), run() should return the count so far: 1, got {short(done)}')
    done, _ = session(['2'], ask_error=KeyboardInterrupt())
    expect(done == 0, f'on Ctrl + C (KeyboardInterrupt), run() should stop and return 0, got {short(done)}')

# ---------------------------------------------------------------- run them
if __name__ == '__main__':
    say('Checking your code\n')
    for name, fn in CHECKS:
        err = run_one(fn)
        results.append(err is None)
        say(f'  {"PASS" if err is None else "FAIL"}  {name}')
        if err is not None:
            say(f'        {explain(err)}')
    passed = sum(results)
    say(f'\n{passed} of {len(results)} checks passed.')
    if passed == len(results):
        say('Your code does everything the checker tests. Now work through the test plan in the guide.')
    OUT.flush()
    os._exit(0 if passed == len(results) else 1)
