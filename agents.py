import os
from crewai import Agent, Task, Crew, Process
from langchain_google_genai import ChatGoogleGenerativeAI
from tools import get_exercise_data, get_nutrition_data, research_injury_modifications

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash", 
    verbose=True, 
    temperature=0.3
)

def build_fitness_crew(user_profile: dict) -> Crew:
    orchestrator = Agent(
        role="Clinical Fitness Coordinator",
        goal="Analyse user medical profiles, recent injuries, and historical fatigue to issue safe boundaries.",
        backstory="You are an elite sports medicine expert. You oversee fitness routines to make sure of zero injury risk.",
        llm=llm,
        allow_delegation=False,
        verbose=False
    )

    coach = Agent(
        role="Elite Strength and Conditioning Coach",
        goal="Design highly optimized daily workout regimes made strictly to user limitations.",
        backstory="An olympic level trainer skilled at working with client physical limitations and injuries.",
        llm=llm,
        allow_delegation=False,
        verbose=False
    )

    dietitian = Agent(
        role="Registered Sports Dietitian",
        goal="Create an exact daily meal blueprint that will meet the metabolic demands of the training target.",
        backstory="A nutrition specialist who builds realistic, high-performance meals plans with micro and macro nutrient verification.",
        llm=llm,
        allow_delegation=False,
        verbose=False
    )

    
    injury_context = research_injury_modifications(user_profile.get("injury", "None"))
    exercise_pool = get_exercise_data("shoulders" if "shoulder" in user_profile.get("injury", "").lower() else "chest")
    nutrition_pool = get_nutrition_data(user_profile.get("goal", "muscle_gain"))

    task_orchestrate = Task(
        description=f"""
        Analyze this raw client profile data: {user_profile}.
        Cross-check it with this specialized medical advisory research: {injury_context}.
        Produce a clear 'Safety directives and constraints summary' specifying what types of movements are restricted.
        """,
        expected_output="A structured summary of physical boundaries, energy considerations and movements not allowed.",
        agent=orchestrator
    )

    task_coach = Task(
        description=f"""
        Using the Safety Directives from the previous step ,construct a daily workout plan.
        Available exercises from API pool: {exercise_pool}.
        Ensure that if the orchestrator flags any injury constraint, you swap banned movements for safe variations.
        """,
        expected_output="A detailed daily workout routing with sets, reps, and clear safety adjustment notes.",
        agent=coach
    )

    task_dietitian = Task(
        description=f"""
        Design a matching day-long menu based on the user's goal: {user_profile.get('goal')}.
        Available verified macros from API database: {nutrition_pool}.
        Balance meals based on the fatigue profile: {user_profile.get('fatigue_level')}.
        """,
        expected_output="A full breakfast, lunch, and dinner meal blueprint with exact macro metrics.",
        agent=dietitian
    )
    return Crew(
        agents=[orchestrator, coach, dietitian],
        tasks=[task_orchestrate, task_coach, task_dietitian],
        process=Process.sequential,
        verbose=True
    )