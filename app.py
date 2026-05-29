import json
from agents import build_fitness_crew

def save_profile(data: dict):
    with open("user_profile.json", "w") as f:
        json.dump(data, f, indent=4)

def run_pipeline_simulation():
    baseline_profile = {
        "name": "Arun",
        "goal": "Muscle Gain",
        "fatigue_level": "Low",
        "injury": "None",
        "historical_sessions_this_week": 3
    }
    save_profile(baseline_profile)
    
    print("\n" + "="*60)
    print(" SIMULATION RUN 1: GENERATING BASELINE ROUTINE ")
    print("="*60)
    
    crew_1 = build_fitness_crew(baseline_profile)
    baseline_result = crew_1.kickoff()
    
    print("\n--- BASELINE RESULTS ---")
    print(baseline_result)

    print("\n" + "="*60)
    print(" SIMULATION RUN 2: SUDDEN CONSTRAINT DETECTED ('Shoulder Impingement') ")
    print("="*60)
    
    adapted_profile = baseline_profile.copy()
    adapted_profile["injury"] = "Acute Shoulder Impingement"
    adapted_profile["fatigue_level"] = "High"
    save_profile(adapted_profile)
    
    crew_2 = build_fitness_crew(adapted_profile)
    adapted_result = crew_2.kickoff()
    
    print()
    print("--- ADAPTED RESULTS ---")
    print(adapted_result)

if __name__ == "__main__":
    run_pipeline_simulation()