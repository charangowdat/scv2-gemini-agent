from tools import get_cutomer_id_by_name, get_customer_opportunities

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

#Test 
# test_get_customer_opportunities()


test_get_cutomer_id_by_name()
