from rapidfuzz import process, utils

def filter_accounts(query: str, records: list[dict], cutoff: int = 65) -> list[dict]:
  account_names = [next(iter(r)) for r in records]
  
  matches = process.extract(
    query, 
    account_names, 
    processor = utils.default_process, 
    score_cutoff=cutoff, 
    limit=None,
  )
  
  
  return [records[m[2]] for m in matches]
  


def optimize_opportunities(api_response):
    opportunities = api_response.get("value", [])

    optimized = []

    for opp in opportunities:
        account = opp.get("account") or {}
        contact = opp.get("primaryContact") or {}
        owner = opp.get("owner") or {}
        revenue = opp.get("expectedRevenueAmount") or {}
        weighted = opp.get("weightedNetAmount") or {}

        optimized.append({
            "id": opp.get("id"),
            "number": opp.get("displayId"),
            "name": opp.get("name"),
            "status": opp.get("statusDescription"),
            "close_date": opp.get("closeDate"),
            "expected_revenue": revenue.get("content"),
            "currency": revenue.get("currencyCode"),
            "probability": opp.get("probability"),
            "weighted_revenue": weighted.get("content"),
            "forecast": opp.get("forecastCategoryDescription"),
            "sales_phase": opp.get("salesPhaseDescription"),

            "account": {
                "id": account.get("id"),
                "name": account.get("description")
            },

            "contact": {
                "id": contact.get("id"),
                "name": contact.get("name"),
                "email": contact.get("email")
            },

            "owner": {
                "id": owner.get("id"),
                "name": owner.get("name")
            },

            "activities": [
                {
                    "id": item.get("id"),
                    "type": item.get("type"),
                    "title": item.get("title"),
                    "status": item.get("status")
                }
                for item in opp.get("worklistItems", [])
            ]
        })

    return optimized
