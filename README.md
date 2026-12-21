# CodeCraft

<<<<<<< HEAD
A place where I practice Python by building small terminal projects.

## Current project: Password Generator #2

A rebuild of my first password generator. The file is `PasswordGenerator#2.py` (it is empty for now while I plan it).

Planned features:

- Easy, Medium, Hard and Custom levels
- Passwords made with the `secrets` module, with at least one of each chosen character type
- A "generate another?" option
- A strength checker that rates a password as Weak, Okay or Strong

## Branches

| Branch | What it holds |
| --- | --- |
| `main` | The current project and its setup (this branch) |
| `main-new-part` | A question-and-answer quiz program |
| `fix/python-quiz-bugs` | Bug fixes for the quiz |
| `code-craft-core` | FunPark, a theme park program, and its build plan (paused, resuming soon) |

## Running a project

You only need Python 3, with no extra packages:

```
python3 "PasswordGenerator#2.py"
```
=======
CodeCraft is my collection of small Python programs that run in the terminal. I write them to practise the basics: input, loops, `if` statements, lists and string handling. Each project lives on its own branch.

## Current project: Password Generator

The current project on `main` is [PasswordGenerator#2.py](PasswordGenerator%232.py), a terminal program that generates passwords.

**Status:** just started. The file is set up but has no code yet.

### How to run

You need Python 3 installed.

```bash
python3 "PasswordGenerator#2.py"
```

Keep the quotes around the file name. Without them, the shell reads everything after `#` as a comment.

On Windows, use `python` or `py` instead of `python3`.

## Branches

| Branch | What's on it |
| --- | --- |
| `main` | The project I'm working on now (Password Generator) and small test code |
| `main-new-part` | `python.py`: a quiz with name and password checks, number and password guessing games, and pick-your-favourite questions (flavours, ice cream, animals) |
| `code-craft-core` | `FunPark.py`: a theme park at the gate, with a name prompt, an age check (15+) and a ride menu, plus a step-by-step build plan in `PLAN.md` |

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
>>>>>>> 4947a95 (Readme Updated and written)
