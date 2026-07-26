# Tournament Scoring System

A Python command-line application for managing tournament registration, recording results, calculating points, and displaying individual and team leaderboards.

## Features

- Register individual participants
- Register teams with up to five members
- Support single-event and multiple-event registrations
- Record wins, draws, and losses
- Apply a points multiplier for single-event registrations
- Prevent duplicate result submissions
- Calculate participant and team ranks automatically
- Display formatted leaderboards
- Validate menu choices, names, and result entries

## Technologies

- Python 3.10+
- PrettyTable

## Installation

Clone the repository and install the dependency:

```bash
pip install -r requirements.txt
```

## Run the application

```bash
python main.py
```

## Run the tests

```bash
python -m unittest discover -s tests
```

## Scoring

| Result | Points |
|---|---:|
| Win | 3 |
| Draw | 1 |
| Loss | 0 |

Single-event registrations receive five times the standard result points.

## Rank thresholds

| Rank | Points |
|---|---:|
| Champion | 15+ |
| Elite | 12-14 |
| Platinum | 9-11 |
| Gold | 6-8 |
| Silver | 3-5 |
| Bronze | 0-2 |

## Project structure

```text
tournament-scoring-system/
|-- main.py
|-- README.md
|-- requirements.txt
|-- tests/
|   `-- test_scoring.py
`-- .gitignore
```

## Future improvements

- Save tournament data to JSON or SQLite
- Add an administrator login
- Build a graphical or web-based interface
