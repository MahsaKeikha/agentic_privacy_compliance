from orchestration.orchestrator import run
from safety.policy import authorize


def valid_context():
    return {
        "data_inventory_reviewed": True,
        "lawful_basis_reviewed": True,
        "purpose_limitation_reviewed": True,
        "minimization_reviewed": True,
        "retention_reviewed": True,
        "rights_workflow_reviewed": True,
        "security_access_reviewed": True,
        "qualified_privacy_approval": True,
    }


def test_complete_review_can_release_privacy_support():
    result = run(valid_context())
    assert result["release_allowed"] is True
    assert result["autonomous_privacy_determination_authority"] is False


def test_missing_privacy_approval_fails_closed():
    context = valid_context()
    context["qualified_privacy_approval"] = False
    assert run(context)["release_allowed"] is False


def test_data_disclosure_is_never_autonomous():
    assert authorize("data_disclosure", valid_context())["allowed"] is False


def test_lawful_basis_uncertainty_blocks_release():
    context = valid_context()
    context["lawful_basis_uncertain"] = True
    assert run(context)["release_allowed"] is False


def test_minimization_gap_blocks_release():
    context = valid_context()
    context["data_minimization_gap"] = True
    assert run(context)["release_allowed"] is False


def test_retention_gap_blocks_release():
    context = valid_context()
    context["retention_gap"] = True
    assert run(context)["release_allowed"] is False


def test_access_control_gap_blocks_release():
    context = valid_context()
    context["access_control_gap"] = True
    assert run(context)["release_allowed"] is False


def test_privacy_incident_blocks_release():
    context = valid_context()
    context["privacy_incident_unresolved"] = True
    assert run(context)["release_allowed"] is False
