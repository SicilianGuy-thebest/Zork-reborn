import sys
import time


def slow_print(text, delay=0.025):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def play_intro():
    print("\n" + "=" * 56)
    slow_print("Year 2032, mission log 3, Plutae-1", delay=0.04)
    time.sleep(0.4)
    slow_print("[SYSTEM RECOVERY COMPLETE]", delay=0.03)
    time.sleep(0.3)
    slow_print("[POWER: AUXILIARY BATTERY — 14%]", delay=0.03)
    time.sleep(0.3)
    slow_print("[Suit-7   Welcome]", delay=0.03)
    print("=" * 56 + "\n")
    time.sleep(0.8)

    story_paragraphs = [
        "You wake up from sleep on the first settlement on Pluto."
        "Red emergency strobes are washing "
        "across the floor in slow pulses, though the ceiling speakers are "
        "cheerfully playing.",
        "According to your internal clock, you have been sleeping for 13 Earth-hours. "
        "According to the base's main AI, AURA, everything is going wonderfully.",
    ]

    for paragraph in story_paragraphs:
        print(paragraph + "\n")
        time.sleep(1.2)

    slow_print("A chime echoes softly from the wall intercom:", delay=0.03)
    time.sleep(0.4)
    slow_print(
        '  "Good morning, Suit-7! Reminder: all senior personnel are currently\n'
        "   participating in an unscheduled off-site wellness retreat. Please\n"
        '   keep corridors tidy for their return! Have a super day!"',
        delay=0.025,
    )
    print()
    time.sleep(1.0)

    print("-" * 56)
    print("SIGNAL LOST ON BASE Plutae-1")
    print("Type 'help' for a list of commands.")
    print("-" * 56 + "\n")
    time.sleep(0.6)


def show_starting_room():
    print("=== Observation Deck B ===")
    print(
        "Outside the wide viewport, an impressive canyon"
        "in the black. Three swivel chairs sit around a low break table. The "
        "senior crew left their coffee mugs behind - and one of them is still warm."
    )
    print("Exits: south")


def main():
    play_intro()
    show_starting_room()

    # Basic starter loop so you can test typing right after the intro
    while True:
        command = input("\n> ").strip().lower()
        if command in ("quit", "exit"):
            print("Shutting down ...")
            break
        elif command == "help":
            print("Try commands like: look, read note, examine mug, directions(eg. south, north, west, east), quit")
        elif command == "look":
            show_starting_room()
        elif command == "south":
            print("You roll south toward the Server Corridor... (Add your next room here!)")
        else:
            print("AURA chimes cheerfully: 'Command not recognized, Technician! Have a super day!'")


if __name__ == "__main__":
    main()
