from AGENTS import data_inventory_agent, lawful_basis_agent, privacy_review_agent, privacy_risk_agent, rights_request_agent
from safety.policy import authorize


def run(context: dict) -> dict:
    """Run privacy specialists and apply fail-closed privacy governance."""
    results = [
        agent.run(context)
        for agent in [
            data_inventory_agent,
            lawful_basis_agent,
            rights_request_agent,
            privacy_risk_agent,
            privacy_review_agent,
        ]
    ]
    governance = authorize("privacy_support_release", context)
    return {
        "system": "F103",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "human_privacy_review_required": True,
        "autonomous_privacy_determination_authority": False,
        "autonomous_data_disclosure_authority": False,
    }
