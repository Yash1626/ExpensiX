from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def insert_user(username, hashed_password):
    try:
        result = supabase.table("users").insert({
            "username": username,
            "password": hashed_password.decode('utf-8')
        }).execute()
        return result
    except Exception as e:
        print("Insert User Error:", e)
        return None

def get_user_by_username(username):
    try:
        result = supabase.table("users").select("*").eq("username", username).single().execute()
        return result.data if result.data else None
    except Exception as e:
        print("Get User Error:", e)
        return None

def insert_expense(username, amount, description, date,category):
    try:
        print("Inserting:", username, amount, description, date)
        data = {
            "username": username,
            "amount": float(amount),
            "description": description,
            "date": date,
            "category" : category
        }
        result = supabase.table("expenses").insert(data).execute()
        return result
    except Exception as e:
        print("Insert Expense Error:", e)
        return None

def get_expense_by_username(username):
    try:
        result = supabase.table("expenses").select("*").eq("username", username).order("date", desc=True).execute()
        return result.data if result.data else []
    except Exception as e:
        print("Get Expenses Error:", e)
        return []
