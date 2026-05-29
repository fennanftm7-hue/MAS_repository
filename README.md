# AI Fitness & Nutrition Multi-Agent System (MAS)

## Overview
This project implements a Multi-Agent System (MAS) designed to generate highly personalized daily fitness and nutritional plans. The system dynamically adapts its recommendations based on a simulated user’s historical data, fatigue levels, fitness goals, and physical limitations (injuries). 

Built using **CrewAI**, the system simulates a collaborative workflow between three specialized AI agents to ensure safety, efficacy, and nutritional balance.

## System Architecture

### The Agents
1. **Clinical Fitness Coordinator (Orchestrator):** Analyzes raw client profile data and cross-references it with medical advisory research to establish strict safety boundaries and movement constraints.
2. **Elite Strength and Conditioning Coach:** Constructs a tailored daily workout plan using available exercises, actively swapping out any movements banned by the Orchestrator for safe variations.
3. **Registered Sports Dietitian:** Designs a matching day-long menu that meets the metabolic demands of the user's goal and fatigue levels, calculating exact macronutrients.

### Tool Integration
The agents interface with custom tool abstractions designed to simulate external API fetching:
* **ExerciseDB Integration:** Fetches targeted exercises based on specific muscle groups and safe variations.
* **USDA FoodData Central Integration:** Retrieves verified macronutrient profiles for meal construction.
* **Medical Research Integration:** Fetches contextual health information to modify routines based on recent injuries.

## Prerequisites
* Python 3.9+
* A valid Google Gemini API Key

## Setup & Installation

**1. Clone or Download the Repository**
Navigate to the project directory in your terminal.

**2. Install Dependencies**
Ensure you have the required frameworks installed by running:
```bash
pip install crewai langchain-google-genai