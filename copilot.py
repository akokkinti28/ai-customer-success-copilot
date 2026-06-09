from openai import OpenAI
from dotenv import load_dotenv
import datetime

load_dotenv()

client = OpenAI()

def get_customer_notes():
    print("Paste customer notes. Type END when finished:")

    lines = []

    while True:
        line = input()

        if line == "END":
            break

        lines.append(line)

    customer_notes = "\n".join(lines)

    return customer_notes

customer_notes = get_customer_notes()




def generate_summary(notes):
    
    prompt = f"""
            You are an enterprise Customer Success Copilot.

            Use only the information provided in the meeting notes.
            Do not invent customer names, goals, risks, or facts.
            If something is missing, write "Not provided."

            Analyze these meeting notes and provide:

            1. Executive Summary
            2. Customer Goals
            3. Risks
            4. Recommended Next Actions
            5. Follow-up Email
            6. Customer Health Score (0-100)
                Provide:
                    - Health Score
                    - Explanation
            7.30/60/90 Day Success Plan

            Meeting Notes:
            {customer_notes}
            """

    response = client.responses.create(
        model="gpt-4o-mini",
        input=prompt
    )

    return  response.output_text



output=generate_summary(customer_notes)

def save_summary(output):

    today=datetime.date.today()
    filename = f"customer_summary_{today}.txt"

    with open(filename, "w") as file:
        file.write(output)

    print(f"Summary saved to {filename}")

save_summary(output)