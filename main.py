# main.py
# Entry point with Python compatibility fix

import collections
import collections.abc

# Fix for experta on Python 3.10+
collections.Mapping = collections.abc.Mapping
collections.MutableMapping = collections.abc.MutableMapping

from experta import KnowledgeEngine
from rules import LaptopTroubleshooter
from facts import Problem


def ask_user():
    print("\n=== Laptop Troubleshooting Expert System ===")

    power = input("Does the laptop turn on? (yes/no): ").lower()
    charging = input("Is the charger plugged in? (yes/no): ").lower()
    battery = input("Does the battery charge? (yes/no): ").lower()
    overheating = input("Is the laptop overheating? (yes/no): ").lower()

    return {
        "power": power == "yes",
        "charging": charging == "yes",
        "battery": battery == "yes",
        "overheating": overheating == "yes"
    }


def run_system():
    engine = LaptopTroubleshooter()
    engine.reset()

    answers = ask_user()

    engine.declare(Problem(**answers))
    engine.run()


if __name__ == "__main__":
    run_system()