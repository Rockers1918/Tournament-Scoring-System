"""Tournament Scoring System.

A command-line application for registering participants, recording results,
and displaying individual and team leaderboards.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Iterable

try:
    from prettytable import PrettyTable
except ImportError as exc:
    raise SystemExit(
        "Missing dependency: prettytable\n"
        "Install it with: pip install prettytable"
    ) from exc


EVENTS = {
    "Football": ("Sporting", "Team"),
    "Quiz": ("Academic", "Team"),
    "Chess": ("Academic", "Individual"),
    "Fitness": ("Sporting", "Individual"),
    "Esports": ("Sporting", "Individual"),
}

VALID_RESULTS = {"W": 3, "D": 1, "L": 0}
MAX_INDIVIDUALS = 20
MAX_TEAM_MEMBERS = 5
SCREEN_WIDTH = 44


@dataclass
class Participant:
    name: str
    registration_type: str
    points: dict[str, int] = field(
        default_factory=lambda: {event: 0 for event in EVENTS}
    )
    recorded_events: set[str] = field(default_factory=set)

    @property
    def total_points(self) -> int:
        return sum(self.points.values())

    @property
    def rank(self) -> str:
        return rank_from_points(self.total_points)


@dataclass
class Team:
    name: str
    members: list[str]
    registration_type: str
    points: dict[str, int] = field(
        default_factory=lambda: {event: 0 for event in EVENTS}
    )
    recorded_events: set[str] = field(default_factory=set)

    @property
    def total_points(self) -> int:
        return sum(self.points.values())

    @property
    def rank(self) -> str:
        return rank_from_points(self.total_points)


participants = [
    Participant("Uma", "S"),
    Participant("Victor", "M"),
    Participant("William", "M"),
    Participant("Xavier", "M"),
    Participant("Yara", "S"),
    Participant("Zoe", "S"),
    Participant("Alex", "M"),
    Participant("Ben", "M"),
    Participant("Carol", "M"),
    Participant("Diana", "S"),
    Participant("Ethan", "S"),
    Participant("Fiona", "M"),
    Participant("Gabriel", "M"),
    Participant("Hannah", "M"),
    Participant("Isaac", "S"),
    Participant("Jasmine", "M"),
    Participant("Kevin", "S"),
    Participant("Lily", "S"),
]

teams = [
    Team("Tigers", ["Alice", "Bob", "Charlie", "David", "Eve"], "S"),
    Team("Sharks", ["Frank", "Grace", "Henry", "Isabella", "Jack"], "S"),
    Team("Rhinos", ["Kate", "Liam", "Mia", "Nathan", "Olivia"], "M"),
    Team("Orca", [], "M"),
]


def clear_screen() -> None:
    """Clear the terminal on Windows, macOS, or Linux."""
    os.system("cls" if os.name == "nt" else "clear")


def pause() -> None:
    input("\nPress Enter to continue...")


def print_header(title: str) -> None:
    """Print a consistent page heading."""
    print("=" * SCREEN_WIDTH)
    print(title.upper().center(SCREEN_WIDTH))
    print("=" * SCREEN_WIDTH)


def print_section(title: str) -> None:
    print(f"\n{title}")
    print("-" * min(len(title), SCREEN_WIDTH))


def print_menu(title: str, options: Iterable[str]) -> None:
    print_header(title)
    for index, option in enumerate(options, start=1):
        print(f"{index}. {option}")
    print("-" * SCREEN_WIDTH)


def print_status(message: str) -> None:
    print(f"\n{message}")


def normalise_name(value: str) -> str:
    """Return a neatly capitalised name while preserving word spacing."""
    return " ".join(part.capitalize() for part in value.strip().split())


def ask_choice(prompt: str, valid_choices: Iterable[str]) -> str:
    """Prompt until the user enters one of the accepted choices."""
    valid = {choice.upper() for choice in valid_choices}

    while True:
        answer = input(prompt).strip().upper()
        if answer in valid:
            return answer
        print_status(f"Invalid input. Choose one of: {', '.join(sorted(valid))}.")


def ask_number(prompt: str, minimum: int, maximum: int) -> int:
    """Prompt until the user enters an integer within the given range."""
    while True:
        answer = input(prompt).strip()
        try:
            number = int(answer)
        except ValueError:
            print_status("Invalid input. Please enter a number.")
            continue

        if minimum <= number <= maximum:
            return number

        print_status(f"Please enter a number between {minimum} and {maximum}.")


def rank_from_points(points: int) -> str:
    """Convert a total score into a rank."""
    if points >= 15:
        return "Champion"
    if points >= 12:
        return "Elite"
    if points >= 9:
        return "Platinum"
    if points >= 6:
        return "Gold"
    if points >= 3:
        return "Silver"
    return "Bronze"


def find_participant(name: str) -> Participant | None:
    return next(
        (participant for participant in participants
         if participant.name.casefold() == name.casefold()),
        None,
    )


def find_team_by_member(name: str) -> Team | None:
    return next(
        (
            team
            for team in teams
            if any(member.casefold() == name.casefold() for member in team.members)
        ),
        None,
    )


def select_event() -> str:
    event_names = list(EVENTS)

    print_section("Events")
    for index, event_name in enumerate(event_names, start=1):
        print(f"{index}. {event_name}")

    selected = ask_number("Select an event: ", 1, len(event_names))
    return event_names[selected - 1]


def show_events() -> None:
    table = PrettyTable(["Event", "Type", "Group"])
    table.align["Event"] = "l"
    table.align["Type"] = "l"
    table.align["Group"] = "l"

    for event_name, (event_type, event_group) in EVENTS.items():
        table.add_row([event_name, event_type, event_group])

    print_section("Tournament Events")
    print(table)


def show_scoring_system() -> None:
    print_header("Scoring System")
    print("Win   3 points")
    print("Draw  1 point")
    print("Loss  0 points")
    print("\nSingle-event registrations receive 5x points.")
    print("Ranks: Bronze, Silver, Gold, Platinum, Elite, Champion")


def ask_registration_type() -> str:
    return ask_choice("Single event (S) or multiple events (M): ", {"S", "M"})


def register_individual() -> None:
    if len(participants) >= MAX_INDIVIDUALS:
        print_status("No spaces are available for additional individual participants.")
        return

    name = normalise_name(input("Participant name: "))

    if not name or any(character.isdigit() for character in name):
        print_status("Please enter a valid name containing no numbers.")
        return

    if find_participant(name) or find_team_by_member(name):
        print_status("A participant with that name is already registered.")
        return

    registration_type = ask_registration_type()

    participants.append(Participant(name, registration_type))
    print_status(f"{name} has been registered successfully.")


def register_team() -> None:
    available_teams = [team for team in teams if len(team.members) < MAX_TEAM_MEMBERS]

    if not available_teams:
        print_status("All teams are full.")
        return

    print_section("Available Teams")
    for index, team in enumerate(available_teams, start=1):
        spaces = MAX_TEAM_MEMBERS - len(team.members)
        print(f"{index}. {team.name:<12} {spaces} space{'s' if spaces != 1 else ''}")

    selected = ask_number("Select a team: ", 1, len(available_teams))
    team = available_teams[selected - 1]

    registration_type = ask_registration_type()
    team.registration_type = registration_type

    while len(team.members) < MAX_TEAM_MEMBERS:
        member_number = len(team.members) + 1
        name = normalise_name(
            input(f"Enter team member {member_number}/{MAX_TEAM_MEMBERS}: ")
        )

        if not name or any(character.isdigit() for character in name):
            print_status("Please enter a valid name containing no numbers.")
            continue

        if find_participant(name) or find_team_by_member(name):
            print_status("That person is already registered.")
            continue

        team.members.append(name)
        print_status(f"{name} added to Team {team.name}.")

    print_status(f"Team {team.name} has been registered successfully.")


def registration_menu() -> None:
    while True:
        clear_screen()
        print_menu(
            "Tournament Registration",
            ["Register an individual", "Register a team", "Return to main menu"],
        )

        choice = ask_number("Choose an option: ", 1, 3)

        if choice == 1:
            register_individual()
            pause()
        elif choice == 2:
            register_team()
            pause()
        else:
            return


def tournament_details_menu() -> None:
    while True:
        clear_screen()
        print_menu(
            "Tournament Details",
            ["View events", "View extra details", "Return to main menu"],
        )

        choice = ask_number("Choose an option: ", 1, 3)

        if choice == 1:
            show_events()
            pause()
        elif choice == 2:
            print_section("Extra Details")
            print("Results determine the final rankings and prizes.")
            print("Thank you for taking part, and good luck!")
            pause()
        else:
            return


def calculate_points(result: str, single_event: bool) -> int:
    points = VALID_RESULTS[result]
    return points * 5 if single_event else points


def has_complete_results(recorded_events: set[str]) -> bool:
    return recorded_events == set(EVENTS)


def record_result_for_participant(participant: Participant) -> None:
    if participant.registration_type == "S":
        if participant.recorded_events:
            print_status(f"A result has already been recorded for {participant.name}.")
            return

        event = select_event()
        result = ask_choice("Result (W/D/L): ", VALID_RESULTS)
        points = calculate_points(result, single_event=True)
        participant.points[event] = points
        participant.recorded_events.add(event)
        print_status(f"{points} points recorded for {participant.name} in {event}.")
        return

    if has_complete_results(participant.recorded_events):
        print_status(f"Results have already been recorded for {participant.name}.")
        return

    for event in EVENTS:
        result = ask_choice(f"{event} result (W/D/L): ", VALID_RESULTS)
        participant.points[event] = calculate_points(result, single_event=False)
        participant.recorded_events.add(event)

    print_status(f"Results recorded for {participant.name}.")


def record_result_for_team(team: Team) -> None:
    if team.registration_type == "S":
        if team.recorded_events:
            print_status(f"A result has already been recorded for Team {team.name}.")
            return

        event = select_event()
        result = ask_choice("Result (W/D/L): ", VALID_RESULTS)
        points = calculate_points(result, single_event=True)
        team.points[event] = points
        team.recorded_events.add(event)
        print_status(f"{points} points recorded for Team {team.name} in {event}.")
        return

    if has_complete_results(team.recorded_events):
        print_status(f"Results have already been recorded for Team {team.name}.")
        return

    for event in EVENTS:
        result = ask_choice(f"{event} result (W/D/L): ", VALID_RESULTS)
        team.points[event] = calculate_points(result, single_event=False)
        team.recorded_events.add(event)

    print_status(f"Results recorded for Team {team.name}.")


def results_menu() -> None:
    name = normalise_name(input("Enter a participant or team-member name: "))

    participant = find_participant(name)
    if participant:
        record_result_for_participant(participant)
        return

    team = find_team_by_member(name)
    if team:
        print_status(f"{name} belongs to Team {team.name}.")
        record_result_for_team(team)
        return

    print_status(f"{name or 'That name'} is not registered.")


def show_leaderboards() -> None:
    individual_table = PrettyTable(
        ["Participant", "Rank", "Total", *EVENTS.keys()]
    )
    team_table = PrettyTable(
        ["Team", "Members", "Rank", "Total", *EVENTS.keys()]
    )
    individual_table.align["Participant"] = "l"
    individual_table.align["Rank"] = "l"
    team_table.align["Team"] = "l"
    team_table.align["Members"] = "l"
    team_table.align["Rank"] = "l"

    for participant in sorted(
        participants,
        key=lambda item: (-item.total_points, item.name.casefold()),
    ):
        individual_table.add_row(
            [
                participant.name,
                participant.rank,
                participant.total_points,
                *participant.points.values(),
            ]
        )

    for team in sorted(
        teams,
        key=lambda item: (-item.total_points, item.name.casefold()),
    ):
        team_table.add_row(
            [
                team.name,
                ", ".join(team.members) or "No members",
                team.rank,
                team.total_points,
                *team.points.values(),
            ]
        )

    print_section("Individual Leaderboard")
    print(individual_table)
    print_section("Team Leaderboard")
    print(team_table)


def main() -> None:
    while True:
        clear_screen()
        print_menu(
            "Tournament Scoring System",
            [
                "Tournament registration",
                "Tournament details",
                "Scoring system",
                "Enter results",
                "View leaderboards",
                "Exit",
            ],
        )

        choice = ask_number("Choose an option: ", 1, 6)
        clear_screen()

        if choice == 1:
            registration_menu()
        elif choice == 2:
            tournament_details_menu()
        elif choice == 3:
            show_scoring_system()
            pause()
        elif choice == 4:
            results_menu()
            pause()
        elif choice == 5:
            show_leaderboards()
            pause()
        else:
            print_status("Thank you for using the Tournament Scoring System.")
            break


if __name__ == "__main__":
    main()
