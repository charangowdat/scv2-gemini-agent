from tools import get_cutomer_id_by_name, get_customer_opportunities
from session_manager import process_message

def test_get_cutomer_id_by_name():
  while True:
    account = input('\nAccount: ')
    if account.lower() == "exit":
      break
    
    print(get_cutomer_id_by_name(account))
  
def test_get_customer_opportunities():
  while True:
    account_id = input('\nAccount ID: ')
    if account_id.lower() == "exit":
      break
  
    print(get_customer_opportunities(account_id))

# also simulationg app.py
def test_multi_user_session_manager():
  user_a = "session_A"
  user_b = "session_B"

  # User A
  print("User A:")
  print(process_message(
      user_a,
      "My customer is Alpha. Find its opportunities."
  ))

  # User B
  print("\nUser B:")
  print(process_message(
      user_b,
      "What customer were we discussing?"
  ))

  # User A follows up
  print("\nUser A:")
  print(process_message(
      user_a,
      "Which opportunity has the highest value?"
  ))
  
# Run tests 
# test_get_customer_opportunities()
test_get_cutomer_id_by_name()
# test_multi_user_session_manager()