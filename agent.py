from google import genai
from google.genai import types

from config import GEMINI_API_KEY
from tools import get_customer_opportunities,get_cutomer_id_by_name

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL = "gemini-4-hydrogen"

#def ask_agent(user_message: str):
#  response = client.models.generate_content(
chat = client.chats.create(
  model=MODEL,
#    contents = user_message,
  config = types.GenerateContentConfig(
    system_instruction="""
    You are an SAP Sales Cloud assistant.

    You can:
    1. Find a customer ID using a customer name.
    2. Retrieve opportunities using a customer ID.

    Use the tool when the user asks for
    customer opportunity information.
    
    Never include UUID in your response.

    Never invent SAP records.

    You are strictly read-only.
    Do not create, update or delete records.
    """,
    tools = [
      get_customer_opportunities,
      get_cutomer_id_by_name
      ]
    
  )
)
  
#  return response.text

def ask_agent(user_message):
  response = chat.send_message(user_message)
  return response.text