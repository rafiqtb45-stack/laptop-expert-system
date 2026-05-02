# rules.py

import collections
import collections.abc

# Fix again here (important if file runs independently)
collections.Mapping = collections.abc.Mapping
collections.MutableMapping = collections.abc.MutableMapping

from experta import KnowledgeEngine, Rule, Fact, MATCH, NOT
from facts import Problem


class LaptopTroubleshooter(KnowledgeEngine):

    # Laptop doesn't turn on and no charging
    @Rule(Problem(power=False, charging=False))
    def no_power_no_charge(self):
        print("\n🔧 Diagnosis: Charger may be faulty.")
        print("💡 Solution: Try another charger or check power outlet.")

    # Laptop doesn't turn on but charger is connected
    @Rule(Problem(power=False, charging=True))
    def battery_dead(self):
        print("\n🔧 Diagnosis: Battery may be dead.")
        print("💡 Solution: Replace the battery.")

    # Laptop works but battery doesn't charge
    @Rule(Problem(power=True, charging=True, battery=False))
    def battery_not_charging(self):
        print("\n🔧 Diagnosis: Battery not charging.")
        print("💡 Solution: Check battery or charging port.")

    # Overheating issue
    @Rule(Problem(overheating=True))
    def overheating_issue(self):
        print("\n🔧 Diagnosis: Overheating detected.")
        print("💡 Solution: Clean fan and improve airflow.")

    # Example of NOT rule (like your teacher's example)
    @Rule(Problem(power=True, charging=True, battery=True, overheating=False),
          salience=-1)
    def no_issue(self):
        print("\n✅ Diagnosis: No major issues detected.")