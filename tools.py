import json
from typing import Dict, Any

def get_exercise_data(target_muscle: str) -> str:
    """Simulates a call to ExerciseDB API to fetch relevant movements."""
    database = {
        "chest": ["Push-ups (3x15)", "Incline Dumbbell Press (3x12)", "Chest Flyes (3x15)"],
        "back": ["Pull-ups (3xMax)", "Bent-over Rows (3x12)", "Lat Pulldowns (3x12)"],
        "legs": ["Bodyweight Squats (4x20)", "Romanian Deadlifts (3x15)", "Lunges (3x12 per leg)"],
        "shoulders": ["Overhead Press (3x12)", "Lateral Raises (3x15)", "Face Pulls (3x15)"],
        "core": ["Plank (3x60s)", "Hanging Leg Raises (3x12)", "Russian Twists (3x20)"]
    }
    muscle = target_muscle.lower().strip()
    exercises = database.get(muscle, database["core"])
    return json.dumps({"target": muscle, "exercises": exercises})

def get_nutrition_data(goal: str) -> str:
    """Simulates a call to USDA FoodData Central API to verify macronutrients."""
    data = {
        "weight_loss": {
            "strategy": "Caloric Deficit (High Protein, Moderate Fat)",
            "meals": [
                {"name": "Breakfast", "items": "Egg white omelet with spinach and whole wheat toast", "macros": "300 kcal, 25g P, 30g C, 8g F"},
                {"name": "Lunch", "items": "Grilled chicken breast with mixed greens and quinoa", "macros": "450 kcal, 40g P, 35g C, 10g F"},
                {"name": "Dinner", "items": "Baked salmon with steamed broccoli and sweet potato", "macros": "500 kcal, 35g P, 40g C, 14g F"}
            ]
        },
        "muscle_gain": {
            "strategy": "Caloric Surplus (High Protein, High Carbohydrate)",
            "meals": [
                {"name": "Breakfast", "items": "4 Whole eggs, oatmeal with peanut butter and a banana", "macros": "700 kcal, 40g P, 75g C, 25g F"},
                {"name": "Lunch", "items": "Lean ground beef with white rice and avocado", "macros": "800 kcal, 50g P, 85g C, 22g F"},
                {"name": "Dinner", "items": "Tuna pasta with olive oil, parmesan, and peas", "macros": "750 kcal, 45g P, 80g C, 18g F"}
            ]
        }
    }
    key = "weight_loss" if "loss" in goal.lower() or "cut" in goal.lower() else "muscle_gain"
    return json.dumps(data[key])

def research_injury_modifications(injury: str) -> str:
    """Simulates Tavily Multi-Hop search for clinical safety constraints."""
    injury_lower = injury.lower()
    if "shoulder" in injury_lower:
        return ("CRITICAL HEALTH ADVISORY: Avoid overhead pressing, heavy lateral raises, or deep dips. "
                "Safe alternatives include incline push-ups against an elevated surface, light face pulls, "
                "and front raises keeping the thumb pointed upwards.")
    elif "knee" in injury_lower:
        return ("CRITICAL HEALTH ADVISORY: Avoid deep weighted squats, lunges, and high-impact jumping. "
                "Safe alternatives include leg extensions, glute bridges, and swimming.")
    return "No acute injury flags detected. Proceed with standard biomechanical safety principles."