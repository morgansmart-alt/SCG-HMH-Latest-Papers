from __future__ import annotations
import numpy as np
import matplotlib.pyplot as plt
import random
from collections import defaultdict
from typing import Dict, List, Any

# ========================== CONSTANTS ==========================
DAYS_PER_YEAR = 365
HBOT_INTERVAL = 5
RNA_EDIT_INTERVAL = 10
SENOLYTIC_INTERVAL = 45
RAPAMYCIN_INTERVAL = 120
PLASMA_INTERVAL = 365
NANOBOT_SCAN_PROB = 0.32
RESTORATION_FACTOR_MAX = 3.5
BASELINE_AGE = 30.0

# ========================== CLASSES ==========================

class BodyRegion:
    """3D anatomical region in the digital twin."""
    def __init__(self, name: str, x: float, y: float, z: float):
        self.name = name
        self.coords = (x, y, z)
        self.epigenetic_age = 30.0
        self.inflammation = 1.0
        self.senescence = 5.0
        self.deviation_score = 0.0

class Nanobot:
    """AI-programmed nanobot for real-time anomaly detection."""
    def __init__(self, bot_id: int):
        self.bot_id = bot_id
        self.location = "systemic_circulation"
        self.detected_anomaly: str | None = None

    def move(self) -> None:
        locations = ["systemic_circulation", "liver", "kidney", "heart", "brain",
                     "lung", "muscle", "bone_marrow", "skin", "pancreas", "colon",
                     "thyroid", "spleen", "retina", "gonads", "adrenal_glands", "thymus"]
        self.location = random.choice(locations)

    def scan(self) -> bool:
        if random.random() < NANOBOT_SCAN_PROB:
            anomalies = ["epigenetic_drift", "telomere_shortening", "senescence",
                         "inflammation", "mtDNA_damage", "proteostasis_loss"]
            self.detected_anomaly = random.choice(anomalies)
            return True
        self.detected_anomaly = None
        return False

    def ping(self) -> Dict:
        return {
            "bot_id": self.bot_id,
            "location": self.location,
            "anomaly": self.detected_anomaly
        }

class GeoMapper:
    """3D geo-mapping engine – 17 regions."""
    def __init__(self):
        region_names = ["systemic_circulation", "liver", "kidney", "heart", "brain",
                        "lung", "muscle", "bone_marrow", "skin", "pancreas", "colon",
                        "thyroid", "spleen", "retina", "gonads", "adrenal_glands", "thymus"]
        self.regions: Dict[str, BodyRegion] = {}
        for i, name in enumerate(region_names):
            x = i % 5 * 0.2 + random.uniform(-0.05, 0.05)
            y = (i // 5) * 0.25 + random.uniform(-0.05, 0.05)
            z = random.uniform(0.1, 0.9)
            self.regions[name] = BodyRegion(name, x, y, z)
        self.history = defaultdict(list)

    def update_from_nanobots(self, pings: List[Dict]):
        for ping in pings:
            if ping["anomaly"]:
                region = self.regions.get(ping["location"])
                if region:
                    region.senescence += 0.8
                    region.inflammation += 0.4

class SleepTracker:
    def __init__(self):
        self.sleep_history: List[float] = []
        self.avg_quality = 82.0

    def simulate_night(self) -> Dict:
        hours = random.uniform(6.2, 9.1)
        quality = random.uniform(65, 98) if hours >= 7.5 else random.uniform(45, 78)
        self.sleep_history.append(quality)
        if len(self.sleep_history) > 30:
            self.sleep_history.pop(0)
        self.avg_quality = sum(self.sleep_history) / len(self.sleep_history) if self.sleep_history else 82.0
        return {"hours": hours, "quality": quality}

class SenolyticScheduler:
    def __init__(self):
        self.cycles = 0

    def trigger(self):
        self.cycles += 1
        return True

class FitnessTracker:
    def __init__(self):
        self.vo2_max = 52.0

    def simulate_session(self) -> float:
        self.vo2_max = min(68.0, self.vo2_max + random.uniform(0.3, 1.6))
        return self.vo2_max

class MicrobiomeTracker:
    def __init__(self):
        self.diversity = 85.0
        self.history: List[float] = []

    def simulate_day(self, sleep_quality: float, vo2: float) -> float:
        self.diversity += random.uniform(-2.8, 1.2)
        if sleep_quality > 85: self.diversity += 4.2
        if vo2 > 55: self.diversity += 2.8
        self.diversity = max(35, min(98, self.diversity))
        self.history.append(self.diversity)
        return self.diversity

    def intervene(self, boost: float = 18.0):
        self.diversity = min(98, self.diversity + boost)

class EndocrineAxis:
    def __init__(self):
        self.hormones = {
            "testosterone": 680.0,
            "dhea": 195.0,
            "igf1": 235.0,
            "cortisol": 14.5
        }
        self.history: Dict[str, List[float]] = {k: [] for k in self.hormones}

    def simulate_day(self):
        for h in self.hormones:
            self.hormones[h] *= random.uniform(0.982, 0.997)
            self.history[h].append(self.hormones[h])
        return self.hormones

    def boost(self, hormone: str, amount: float):
        if hormone in self.hormones:
            self.hormones[hormone] = min(self.hormones[hormone] * 1.35, self.hormones[hormone] + amount)

class NeuralinkInterface:
    def modulate_intervention(self, deviation: float, brain_data: Dict, sleep_quality: float,
                              microbiome: float, hormones: Dict) -> str:
        if brain_data.get("neuroinflammation", 0) > 22 or deviation > 20:
            return "CRITICAL → 42 Hz gamma + urgent RNA edit + senolytic"
        elif sleep_quality < 65 or microbiome < 60:
            return "Recovery mode → NAD+ + plasma factors + deep sleep protocol"
        elif hormones.get("testosterone", 0) < 450:
            return "Low T detected → 38 Hz + hormone-optimized peptides"
        return "Optimal → Standard maintenance"

# ========================== MAIN ORCHESTRATOR ==========================

class GuardianAI:
    def __init__(self):
        self.geo_mapper = GeoMapper()
        self.nanobots = [Nanobot(i) for i in range(200)]
        self.neuralink = NeuralinkInterface()
        self.sleep_tracker = SleepTracker()
        self.senolytic = SenolyticScheduler()
        self.fitness = FitnessTracker()
        self.microbiome = MicrobiomeTracker()
        self.endocrine = EndocrineAxis()

        # Baseline digital twin data
        self.current_data: Dict[str, float] = {
            'epigenetic_age': 30.0,
            'pulse_wave_velocity': 7.5,
            'inflammation_crp': 0.8,
            'nad_level': 90.0,
            'telomere_length': 8.5,
            'senescent_cells': 5.0,
            'microbiome_diversity': 85.0,
        }

        self.dna_expression = {"TERT": 1.0, "FOXO3": 1.0, "SIRT1": 1.0}  # example
        self.deviation_history: List[float] = []
        self.epigenetic_history: List[float] = [30.0]
        self.restoration_factor = 1.00

    def calculate_deviation(self) -> float:
        keys = ['epigenetic_age', 'pulse_wave_velocity', 'inflammation_crp', 'nad_level',
                'telomere_length', 'senescent_cells']
        weights = [0.38, 0.14, 0.16, 0.14, 0.10, 0.08]
        total = 0.0

        for k, w in zip(keys, weights):
            baseline = BASELINE_AGE if k != 'nad_level' else 90.0
            diff = (self.current_data[k] - baseline) / baseline
            total += w * diff * 100

        # Microbiome & hormone modifiers
        micro_penalty = max(0, (85 - self.current_data.get('microbiome_diversity', 85)) * 0.4)
        total += micro_penalty
        return max(0.0, total)

    def run_day(self, day: int) -> None:
        # === Daily biological drift ===
        self.current_data['epigenetic_age'] += random.uniform(0.0027, 0.008)
        self.current_data['senescent_cells'] += random.uniform(0.03, 0.12)
        self.current_data['inflammation_crp'] += random.uniform(-0.05, 0.18)
        self.current_data['nad_level'] *= random.uniform(0.995, 0.999)

        # Nanobot patrol
        pings = []
        for bot in self.nanobots:
            bot.move()
            if bot.scan():
                pings.append(bot.ping())
        self.geo_mapper.update_from_nanobots(pings)

        # Daily trackers
        sleep = self.sleep_tracker.simulate_night()
        vo2 = self.fitness.simulate_session() if random.random() < 0.78 else self.fitness.vo2_max
        micro = self.microbiome.simulate_day(sleep["quality"], vo2)
        hormones = self.endocrine.simulate_day()

        self.current_data['microbiome_diversity'] = micro

        # === Scheduled Interventions ===
        if day % SENOLYTIC_INTERVAL == 0:
            print(f"Day {day:4d} | 💊 Senolytic cycle")
            self.senolytic.trigger()
            self.current_data['senescent_cells'] *= 0.72
            for region in self.geo_mapper.regions.values():
                region.senescence *= 0.75

        if day % RAPAMYCIN_INTERVAL == 0:
            print(f"Day {day:4d} | 🔥 Rapamycin cycle (mTOR inhibition)")
            self.current_data['senescent_cells'] *= 0.68
            self.restoration_factor = min(RESTORATION_FACTOR_MAX, self.restoration_factor + 0.22)

        if day % PLASMA_INTERVAL == 0 and day > 0:
            print(f"Day {day:4d} | 🩸 Young plasma factors / dilution session")
            self.current_data['epigenetic_age'] -= random.uniform(3.2, 5.8) * self.restoration_factor
            self.microbiome.intervene(22.0)

        if day % HBOT_INTERVAL == 0:
            print(f"Day {day:4d} | 🫁 HBOT + frequency session")
            self.current_data['nad_level'] += 12.0
            self.current_data['telomere_length'] += 0.08

        if day % RNA_EDIT_INTERVAL == 0:
            print(f"Day {day:4d} | 🧬 RNA AI edit")
            self.current_data['epigenetic_age'] -= random.uniform(0.8, 1.7) * self.restoration_factor

        # Final daily update
        deviation = self.calculate_deviation()
        self.deviation_history.append(deviation)
        self.epigenetic_history.append(self.current_data['epigenetic_age'])

    def run_full_simulation(self, days: int = 730):
        print("🚀 Starting Guardian System v7.0 – Full multi-omics restoration active\n")
        for day in range(1, days + 1):
            self.run_day(day)
            if day % 90 == 0:
                print(f"Day {day:4d} | Deviation: {self.deviation_history[-1]:6.1f}% | "
                      f"Restoration: {self.restoration_factor:.2f}× | "
                      f"Sleep: {self.sleep_tracker.avg_quality:.1f}% | "
                      f"Microbiome: {self.microbiome.diversity:.1f}%")

        self.print_final_report()

    def print_final_report(self):
        print("\n" + "="*100)
        print("GUARDIAN SYSTEM v7.0 SIMULATION COMPLETE")
        print(f"Final deviation from baseline     : {self.deviation_history[-1]:.1f}%")
        print(f"Peak restoration factor           : {self.restoration_factor:.2f}×")
        print(f"Final epigenetic age              : {self.current_data['epigenetic_age']:.1f} years")
        print(f"Senolytic cycles                  : {self.senolytic.cycles}")
        print(f"30-day avg sleep quality          : {self.sleep_tracker.avg_quality:.1f}%")
        print(f"Final microbiome diversity        : {self.microbiome.diversity:.1f}%")
        print(f"Testosterone (final)              : {self.endocrine.hormones['testosterone']:.0f} ng/dL")
        print("="*100)
        self.plot_results()

    def plot_results(self):
        fig, axs = plt.subplots(2, 2, figsize=(16, 11))
        days = list(range(len(self.deviation_history)))

        axs[0, 0].plot(days, self.deviation_history, color='red')
        axs[0, 0].set_title('Biological Deviation (%)')
        axs[0, 0].set_ylabel('Deviation')

        axs[0, 1].plot(days, self.epigenetic_history, color='blue')
        axs[0, 1].set_title('Epigenetic Age (years)')
        axs[0, 1].set_ylabel('Age')

        axs[1, 0].plot(self.microbiome.history, color='green')
        axs[1, 0].set_title('Microbiome Diversity')
        axs[1, 0].set_ylabel('% Diversity')

        axs[1, 1].plot([h['testosterone'] for h in [self.endocrine.history]], color='orange')  # simplified
        axs[1, 1].set_title('Testosterone (ng/dL)')

        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    guardian = GuardianAI()
    guardian.run_full_simulation(days=730)   # Change to 3650 for a full decade