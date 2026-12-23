# CodeCraft

CodeCraft is my collection of small Python programs that run in the terminal. I write them to practise the basics: input, loops, `if` statements, lists and string handling. Each project lives on its own branch.

## Current project: Password Generator #2

A rebuild of my first password generator. The file is [PasswordGenerator#2.py](PasswordGenerator%232.py).

Features:

- Easy, Medium, Hard and Custom levels
- Passwords made with `random.SystemRandom()`, which uses the operating system's secure randomness, with at least one of each chosen character type
- A "generate another?" option
- A strength checker that rates each password as Weak, Okay or Strong

### How to run

You only need Python 3, with no extra packages:

```bash
python3 "PasswordGenerator#2.py"
```

Keep the quotes around the file name. Without them, the shell reads everything after `#` as a comment.

On Windows, use `python` or `py` instead of `python3`.

## Branches

| Branch | What it holds |
| --- | --- |
| `main` | The current project and its setup (this branch) |
| `main-new-part` | `python.py`: a quiz with name and password checks, number and password guessing games, and pick-your-favourite questions (flavours, ice cream, animals) |
| `fix/python-quiz-bugs` | Bug fixes for the quiz |
| `code-craft-core` | `FunPark.py`: a theme park program with a name prompt, an age check (15+) and a ride menu, plus a build plan in `PLAN.md` (paused, resuming soon) |

To try one of the other projects, switch to its branch:

```bash
git checkout main-new-part
python3 python.py
```

## What I'm practising

- Getting and checking what the user types (`input()`, `.strip()`, `.isdigit()`)
- `while` loops that keep asking until the answer is valid
- Lists, and `for` loops that print numbered menus
- f-strings for friendly messages
