#!/usr/bin/env python3
# # Installeren:
#   python -m venv .venv
#   source .venv/bin/activate       # Windows: .venv\Scripts\activate
#   pip install numpy matplotlib scikit-fuzzy
# Starten:
#   python robot_fuzzy_demo.py
#
# De demo gebruikt twee metingen:
# - afstand tot een obstakel (cm)
# - snelheid waarmee het obstakel dichterbij komt (cm/s)
#
# Uitkomst: een snelheidslimiet en drie PNG-grafieken.

import math
import numpy as np
import matplotlib.pyplot as plt
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Invoer en waarden
# Een echte sensor levert distance_cm.
distance = ctrl.Antecedent(np.arange(0, 201, 1), "distance_cm")
closing_speed = ctrl.Antecedent(np.arange(0, 101, 1), "closing_speed_cm_s")
speed_limit = ctrl.Consequent(np.arange(0, 101, 1), "speed_limit_percent")

# Afstand: dichtbij is gevaarlijk, ver weg is veilig.
distance["danger"] = fuzz.trapmf(distance.universe, [0, 0, 15, 35])
distance["near"] = fuzz.trimf(distance.universe, [20, 55, 100])
distance["clear"] = fuzz.trapmf(distance.universe, [75, 110, 200, 200])

# Naderingssnelheid: hoe snel het obstakel dichterbij komt.
closing_speed["slow"] = fuzz.trapmf(closing_speed.universe, [0, 0, 10, 25])
closing_speed["medium"] = fuzz.trimf(closing_speed.universe, [15, 40, 65])
closing_speed["fast"] = fuzz.trapmf(closing_speed.universe, [50, 75, 100, 100])

# Actie van de regelaar.
speed_limit["stop"] = fuzz.trapmf(speed_limit.universe, [0, 0, 5, 15])
speed_limit["crawl"] = fuzz.trimf(speed_limit.universe, [5, 22, 40])
speed_limit["slow"] = fuzz.trimf(speed_limit.universe, [30, 50, 70])
speed_limit["normal"] = fuzz.trapmf(speed_limit.universe, [60, 80, 100, 100])

# 2. Regels. '&' betekent EN; '|' betekent OF.
rules = [
    ctrl.Rule(distance["danger"], speed_limit["stop"]),
    ctrl.Rule(distance["near"] & closing_speed["fast"], speed_limit["stop"]),
    ctrl.Rule(distance["near"] & closing_speed["medium"], speed_limit["crawl"]),
    ctrl.Rule(distance["near"] & closing_speed["slow"], speed_limit["slow"]),
    ctrl.Rule(distance["clear"] & closing_speed["fast"], speed_limit["slow"]),
    ctrl.Rule(distance["clear"] & closing_speed["medium"], speed_limit["normal"]),
    ctrl.Rule(distance["clear"] & closing_speed["slow"], speed_limit["normal"]),
]

controller = ctrl.ControlSystem(rules)


def advies(distance_cm: float, closing_cm_s: float) -> float:
    """Voer één fuzzy inference uit en geef een snelheidslimiet van 0–100% terug."""
    if not (math.isfinite(distance_cm) and math.isfinite(closing_cm_s)):
        raise ValueError("Ongeldige sensormeting: kies uit veiligheid voor stoppen.")

    # Waarden buiten het bereik worden begrensd.
    distance_cm = float(np.clip(distance_cm, 0, 200))
    closing_cm_s = float(np.clip(closing_cm_s, 0, 100))

    simulation = ctrl.ControlSystemSimulation(controller)
    simulation.input["distance_cm"] = distance_cm
    simulation.input["closing_speed_cm_s"] = closing_cm_s
    simulation.compute()
    return float(simulation.output["speed_limit_percent"])


def label(limit: float) -> str:
    if limit < 15:
        return "STOPPEN"
    if limit < 40:
        return "ZEER LANGZAAM RIJDEN"
    if limit < 70:
        return "LANGZAAM RIJDEN"
    return "NORMAAL RIJDEN"


def make_plots(example_distance: float, example_closing_speed: float) -> None:
    """Sla membership-grafieken en het defuzzificatieresultaat op als PNG."""
    distance.view()
    plt.title("Fuzzy sets: afstand tot obstakel")
    plt.savefig("01_distance_memberships.png", dpi=160, bbox_inches="tight")
    plt.close()

    closing_speed.view()
    plt.title("Fuzzy sets: naderingssnelheid")
    plt.savefig("02_closing_speed_memberships.png", dpi=160, bbox_inches="tight")
    plt.close()

    simulation = ctrl.ControlSystemSimulation(controller)
    simulation.input["distance_cm"] = example_distance
    simulation.input["closing_speed_cm_s"] = example_closing_speed
    simulation.compute()
    speed_limit.view(sim=simulation)
    plt.title("Defuzzificatie: berekende snelheidslimiet")
    plt.savefig("03_defuzzification_result.png", dpi=160, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    # Vervang deze waarden door echte sensormetingen:
    # distance_cm = read_ultrasonic_sensor()
    # closing_cm_s = max(0, (previous_distance - distance_cm) / delta_time_seconds)
    measurements = [
        (18, 10),   # erg dichtbij: stoppen
        (55, 45),   # nabij en snel naderend: sterk afremmen
        (145, 8),   # vrij pad: normaal rijden
    ]

    for distance_cm, closing_cm_s in measurements:
        limit = advies(distance_cm, closing_cm_s)
        print(
            f"Afstand: {distance_cm:5.1f} cm | "
            f"Naderen: {closing_cm_s:5.1f} cm/s | "
            f"Snelheidslimiet: {limit:5.1f}% -> {label(limit)}"
        )

    make_plots(example_distance=55, example_closing_speed=45)
    print("\nGrafieken opgeslagen als 01_distance_memberships.png, "
          "02_closing_speed_memberships.png en 03_defuzzification_result.png.")