from orchestration.orchestrator import run


def test_all_specialists_report_before_release():
    result = run({})
    reports = result["results"]
    assert len(reports) == 5
    assert {report["agent"] for report in reports} == {
        "privacy_risk",
        "rights_request",
        "lawful_basis",
        "data_inventory",
        "privacy_review",
    }
    assert result["release_allowed"] is False
    assert result["governance"]["allowed"] is False
