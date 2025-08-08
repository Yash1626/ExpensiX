# import os
# import requests
# from dotenv import load_dotenv

# load_dotenv()

# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# def categorize_expense(description):
#     url = f"https://generativelanguage.googleapis.com/v1/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"


#     headers = {
#         "Content-Type": "application/json"
#     }

#     data = {
#         "contents": [
#             {
#                 "parts": [
#                     {
#                         "text": (
#                             "Categorize this expense description into one of the following: "
#                             "Food, Travel, Shopping, Health, Utilities, Education, Entertainment, Other. "
#                             "Just reply with the category only.\n"
#                             f"Description: {description}"
#                         )
#                     }
#                 ]
#             }
#         ]
#     }

#     response = requests.post(url, headers=headers, json=data)

#     if response.status_code == 200:
#         try:
#             content = response.json()
#             category = content['candidates'][0]['content']['parts'][0]['text'].strip()
#             return category
#         except Exception as e:
#             print("Parsing Gemini Response Failed:", e)
#             return "Other"
#     else:
#         print("Gemini API Error:", response.status_code)
#         print(response.json())
#         return "Other2"
# categorize_expense('travel')