import os
from google import generativeai as g

from google.generativeai import types
from colorama import Fore,Style

client=g.configure(api_key="AIzaSyAfQFi3TK_-JbRXkr60IuJQ6q33bosuWMK")

def generate_response(prompt, temperature=0.3):

    try:
        contents=[types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def reinforcement_learning_activity():

    print(Fore.GREEN + "\n=== REINFORCEMENT LEARNING ACTIVITY ===\n" + Style.RESET_ALL)


    prompt=input(Fore.RED + "Enter a prompt for the AI model (e.g., 'Describe the lion'): " + Style.RESET_ALL)
    initial_response=generate_response(prompt)
    print(f"\nInitial AI response: {initial_response}")


    rating=int(input(Fore.YELLOW + "Rate the response from 1 (bad) to 5 (good): " + Style.RESET_ALL))
    feedback=input(Fore.CYAN + "Provide feedback for improvement: " + Style.RESET_ALL)


    improved_response=f"{initial_response} (Improved with your feedback: {feedback})"
    print(Fore.GREEN + f"\nImproved AI response: {improved_response}" + Style.RESET_ALL)


    print(Fore.RED + "\nReflection:" + Style.RESET_ALL)
    print(Fore.RED + "1. How did the mode;'s response improve with feedback?" + Style.RESET_ALL)
    print(Fore.RED + "2. How does reinforcement learning help AI to improve its performance over time?" + Style.RESET_ALL)

def role_based_prompt_activity():

    print("\n=== ROLE-BASED PROMPTS ACTIVITY ===\n")


    category=input(Fore.YELLOW + "Enter a category (e.g., science, history, math): " + Style.RESET_ALL)
    item=input(Fore.CYAN + f"Enter a specific {category} topic (e.g., 'photosynthesis' for science): " + Style.RESET_ALL)


    teacher_prompt=f"You are a teacher. Explain {item} in simple terms."
    expert_prompt=f"You are an expert in {category}. Explain {item} in a detailed, technical manner."
    

    teacher_response=generate_response(teacher_prompt)
    expert_response=generate_response(expert_prompt)

    print(Fore.GREEN + f"\n--- Teacher's Perspective ---\n{teacher_response}" + Style.RESET_ALL)
    print(Fore.RED + f"\n--- Expert's Perspective ---\n{expert_response}" + Style.RESET_ALL)


    print(Fore.YELLOW + "\nReflection:" + Style.RESET_ALL)
    print(Fore.YELLOW + "1. How did the AI's response differ between the teacher's and expert's perspectives?" + Style.RESET_ALL)
    print(Fore.YELLOW + "2. How can role-based prompts help tailor AI responses for different contexts?" + Style.RESET_ALL)

def run_activity():

    print(Fore.GREEN + "\n=== AI Learning Activity ===" + Style.RESET_ALL)


    activity_choice=input(Fore.RED + "Which activity would you like to run? (1: Reinforcement Learning, 2:Role-based Prompts): " + Style.RESET_ALL)

    if activity_choice=="1":
        reinforcement_learning_activity()
    elif activity_choice=="2":
        role_based_prompt_activity()
    else:
        print("Invalid choice. Please choose either 1 or 2.")
    
if __name__=="__main__":
    run_activity()