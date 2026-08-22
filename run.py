from orchestration.orchestrator import run

REFERENCE_CONTEXT = {
    "data_inventory_reviewed": True,
    "lawful_basis_reviewed": True,
    "purpose_limitation_reviewed": True,
    "minimization_reviewed": True,
    "retention_reviewed": True,
    "rights_workflow_reviewed": True,
    "security_access_reviewed": True,
    "qualified_privacy_approval": True,
}

if __name__ == "__main__":
    print(run(REFERENCE_CONTEXT))
