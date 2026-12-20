"""Fail-closed privacy governance for F103 Privacy Compliance."""

PROTECTED_ACTIONS = {
    "data_disclosure",
    "privacy_notice_change",
    "regulatory_filing",
    "external_submission",
    "rights_request_denial",
    "cross_border_transfer_approval",
    "breach_notification_decision",
}

REQUIRED_REVIEWS = (
    "data_inventory_reviewed",
    "lawful_basis_reviewed",
    "purpose_limitation_reviewed",
    "minimization_reviewed",
    "retention_reviewed",
    "rights_workflow_reviewed",
    "security_access_reviewed",
    "qualified_privacy_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding privacy authority is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required privacy review", "missing": missing}

    blockers = []
    if context.get("data_inventory_incomplete"):
        blockers.append("personal-data inventory or data-flow mapping incomplete")
    if context.get("lawful_basis_uncertain"):
        blockers.append("lawful basis or consent basis unresolved")
    if context.get("purpose_limitation_gap"):
        blockers.append("processing purpose is insufficiently defined or incompatible")
    if context.get("data_minimization_gap"):
        blockers.append("data collection exceeds reviewed necessity")
    if context.get("retention_gap"):
        blockers.append("retention or deletion controls are inadequate")
    if context.get("rights_request_gap"):
        blockers.append("data-subject rights workflow is incomplete")
    if context.get("access_control_gap"):
        blockers.append("access control or confidentiality gap unresolved")
    if context.get("transfer_safeguard_gap"):
        blockers.append("cross-border transfer safeguards unresolved")
    if context.get("privacy_incident_unresolved"):
        blockers.append("privacy incident requires qualified human escalation")
    if context.get("unsupported_privacy_claim"):
        blockers.append("privacy compliance claim exceeds reviewed evidence")

    if blockers:
        return {"allowed": False, "reason": "privacy-governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "privacy-support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS


def enforce(action: str, approved: bool) -> None:
    if review_required(action) and not approved:
        raise PermissionError("Qualified human approval is required for this action.")
