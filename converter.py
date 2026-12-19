"""converter.py: start the unit converter. Done for you.

    python converter.py                                   the menu: you type the answers
    python converter.py --replay data/sample-session.txt  the menu, with the answers read from a file

--replay types each line of the file as if you had typed it, and shows it after the prompt. It makes the
same sample run every time, ready to copy into your README, and it is a quick way to retest wrong input.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from menu import run


def replay_from(path: str):
    """An ask() that answers each prompt with the next line of a file, as if it had been typed."""
    answers = iter(Path(path).read_text(encoding='utf-8').splitlines())

    def ask(prompt: str) -> str:
        answer = next(answers, None)
        if answer is None:              # no lines left: the same as pressing Ctrl + Z or Ctrl + D
            raise EOFError
        print(prompt + answer)
        return answer
    return ask


def main(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(description='Convert length, weight and temperature.')
    parser.add_argument('--replay', metavar='FILE',
                        help='type the answers from FILE, one per line (for a sample run or a retest)')
    args = parser.parse_args(argv)
    ask = replay_from(args.replay) if args.replay else input
    done = run(ask, print)
    print(f'Done: {done} conversion{"" if done == 1 else "s"}. Goodbye.')


if __name__ == '__main__':
    main()
