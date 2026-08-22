from orchestration.orchestrator import run


def base():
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


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "qualified_privacy_approval": False}, False),
    ({**base(), "data_inventory_incomplete": True}, False),
    ({**base(), "lawful_basis_uncertain": True}, False),
    ({**base(), "purpose_limitation_gap": True}, False),
    ({**base(), "data_minimization_gap": True}, False),
    ({**base(), "retention_gap": True}, False),
    ({**base(), "transfer_safeguard_gap": True}, False),
    ({**base(), "privacy_incident_unresolved": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        passed += run(context)["release_allowed"] is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
