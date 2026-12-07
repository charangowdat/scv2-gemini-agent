from sap_client import get_opportunities, get_id_name
from utils import filter_accounts, optimize_opportunities

def get_customer_opportunities(customer_id: str):
  """
  Retrieve opportunities belonging to a customer.

  Args:
  customer_id: SAP customer account identifier.
  """
  
  opportunities = get_opportunities(customer_id)
  
  return optimize_opportunities(opportunities)

customer_cache = []
def get_cutomer_id_by_name(account_name: str):
  """
  Search SAP customers by name and return closest matching {name: customer_id} pairs.
  If you get the multiple accounts please confirm with the user.

  Args:
    customer_name: Customer name or partial name (e.g., "Acme Corp").
  """
  
  global customer_cache
  
  if not customer_cache:
    customer_cache = get_id_name()
  
  return filter_accounts(account_name, customer_cache)

