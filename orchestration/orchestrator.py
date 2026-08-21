from AGENTS import data_inventory_agent,lawful_basis_agent,rights_request_agent,privacy_risk_agent,privacy_review_agent

def run(context): return [a.run(context) for a in [data_inventory_agent,lawful_basis_agent,rights_request_agent,privacy_risk_agent,privacy_review_agent]]
