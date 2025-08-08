import instructor
from openai import OpenAI
from models.expense import ExpenseCategory  # import the model you just created

# Patch OpenAI with instructor
client = instructor.patch(OpenAI())

def categorize_expense(description: str) -> ExpenseCategory:
    messages = [
        {
            "role": "system",
            "content": (
                "You are an AI assistant that classifies expenses into categories."
                " Given a short text, identify the most appropriate category."
            )
        },
        {
            "role": "user",
            "content": f"Classify this expense: {description}"
        }
    ]

    response = client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        response_model=ExpenseCategory,  # This is the key line!
    )

    return response  # This will be an instance of ExpenseCategory
