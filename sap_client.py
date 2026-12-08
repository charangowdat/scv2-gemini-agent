import requests

from config import (SAP_BASE_URL, SAP_USERNAME, SAP_PASSWORD)

def get_opportunities(customer_id: str):
  url = f"{SAP_BASE_URL}/sap/c4c/api/v1/opportunity-service/opportunities"
  print(url)
  params = { "$filter": f"account.displayId eq '{customer_id}'" }
  
  response = requests.get(
    url,
    params=params,
    auth=(SAP_USERNAME, SAP_PASSWORD),
    headers={
      "Accept": "application/json"
    },
    timeout=30
  )
  
  response.raise_for_status()
  
  return response.json()

def get_id_name():
  url = f"{SAP_BASE_URL}/sap/c4c/api/v1/account-service/accounts"
  print(url)
  
  response = requests.get(
    url,
    auth=(SAP_USERNAME, SAP_PASSWORD),
    headers={
      "Accept": "application/json"
    },
    params={"$select": "displayId,formattedName"},
    timeout=30
  )
  
  response.raise_for_status()
  
  data = response.json()
  result = [
    {item.get("formattedName"): item.get("displayId")}
    for item in data.get("value", [])
  ]
  if result:
    print(f"Fetched {len(result)} accounts")
  
  return result
  
