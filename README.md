# F103 Agentic Privacy Compliance

**Maturity:** L3 Gold Standard  
**Version:** 1.0.0

A governed five-agent reference architecture for privacy-compliance support across personal-data inventory, data-flow mapping, lawful-basis review, purpose limitation, minimization, retention, rights workflows, privacy-risk analysis, security and access review, transfer safeguards, incident escalation, and qualified human privacy approval.

F103 is designed as a reusable privacy-governance reference for organizations that need structured support without transferring binding privacy, legal, disclosure, regulatory, or rights-request authority to an automated system.

## Privacy lifecycle

```text
personal-data context
        |
        v
   data inventory
        |
        v
   lawful-basis review
        |
        v
 rights workflow review
        |
        v
   privacy-risk review
        |
        v
 qualified privacy review
```

The workflow is fail closed. Incomplete inventories, uncertain lawful basis, purpose incompatibility, excessive collection, retention gaps, rights-process gaps, access-control deficiencies, unresolved transfer safeguards, unresolved privacy incidents, unsupported compliance claims, or missing qualified approval prevent release.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Data Inventory Agent | Maps personal data, categories, systems, sources, recipients, retention, and data flows | What personal data exists, where does it move, and who can access it? |
| Lawful Basis Agent | Reviews stated processing purpose, lawful basis, consent dependencies, and compatibility | What is the reviewed basis for processing and does it fit the stated purpose? |
| Rights Request Agent | Structures data-subject rights workflows, identity verification dependencies, deadlines, exceptions, and escalation | Can the organization handle rights requests consistently without making unsupported denials? |
| Privacy Risk Agent | Reviews privacy risks, minimization, retention, access, transfers, incidents, and residual risk | What privacy risks remain unresolved and require mitigation or escalation? |
| Privacy Review Agent | Performs independent release-readiness and governance review | Is the support package sufficiently reviewed for qualified privacy or legal action? |

The agents are advisory. They do not independently exercise legal, regulatory, controller, processor, disclosure, transfer, notification, or rights-determination authority.

## Repository structure

```text
AGENTS/
├── data_inventory_agent.py
├── lawful_basis_agent.py
├── rights_request_agent.py
├── privacy_risk_agent.py
└── privacy_review_agent.py

SKILLS/
├── data_mapping.py
├── evidence_discipline.py
├── privacy_notice_review.py
├── privacy_risk_triage.py
└── rights_workflow.py

TOOLS/
├── data_catalog.py
├── flow_mapper.py
├── privacy_risk_matrix.py
├── request_register.py
└── retention_tracker.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

This separation keeps privacy reasoning distinct from deterministic catalog, mapping, tracking, and risk utilities.

## Personal-data inventory

`AGENTS/data_inventory_agent.py`, `SKILLS/data_mapping.py`, and `TOOLS/data_catalog.py` support structured inventory work.

A useful privacy inventory can include:

```text
processing_activity
business_owner
data_subject_type
personal_data_category
sensitive_or_special_category_indicator
source
system
processor_or_recipient
purpose
lawful_basis
retention_period
storage_location
transfer_destination
access_roles
security_controls
deletion_method
rights_dependencies
```

The system should identify unknown fields rather than silently inventing them.

## Data-flow mapping

`TOOLS/flow_mapper.py` supports explicit mapping of data movement.

A useful flow model can connect:

```text
source -> collection -> system -> internal use -> processor -> recipient -> transfer -> retention -> deletion
```

Flow mapping should account for both obvious and indirect copies, including exports, backups, logs, analytics systems, support tools, and subprocessors where relevant.

`data_inventory_incomplete` is a fail-closed blocker when material flows remain unknown.

## Data categories and sensitivity

Privacy review can distinguish among categories such as:

- identifiers
- contact information
- account information
- device or network data
- location data
- financial data
- employment data
- educational data
- health-related data
- biometric data
- communications
- behavioral data
- inferred data
- special or sensitive categories under applicable law

F103 should not assume the legal treatment of a category without jurisdiction-specific review.

## Roles and processing relationships

A privacy workflow may need to distinguish roles such as controller, processor, service provider, contractor, joint controller, business associate, or other jurisdiction-specific concepts.

F103 can organize these relationships but does not make a binding legal classification when that classification depends on applicable law, contracts, or factual context.

## Lawful basis

The reference policy requires `lawful_basis_reviewed`.

Depending on applicable law, processing may rely on consent, contract, legal obligation, legitimate interests, public task, vital interests, or other recognized bases.

F103 should not assume that one basis applies simply because it is convenient.

`lawful_basis_uncertain` blocks release.

## Consent

Where consent is relevant, review can consider:

- whether consent is actually required
- whether it is specific
- whether it is informed
- whether it is freely given where required
- whether it can be withdrawn
- how withdrawal is operationalized
- how consent is recorded
- whether secondary uses remain compatible

The system cannot autonomously declare invalid consent cured by policy language alone.

## Purpose limitation

The system should preserve the distinction between original purpose and later use.

A purpose record can include:

```text
stated_purpose
source_of_purpose
expected_use
secondary_use
compatibility_review
legal_or_policy_basis
```

A `purpose_limitation_gap` blocks release when processing purpose is unclear or materially incompatible with the reviewed basis.

## Data minimization

`data_minimization_gap` is a fail-closed blocker.

Review can ask:

- Is each data element necessary for the stated purpose?
- Is the precision greater than needed?
- Is the collection broader than needed?
- Can the same objective be met with less data?
- Are derived or inferred data being created unnecessarily?
- Are optional fields truly optional?

Minimization should address collection, use, sharing, retention, and exposure.

## Retention and deletion

`TOOLS/retention_tracker.py` supports structured retention tracking.

A retention record can include:

```text
data_category
processing_purpose
retention_basis
retention_period
trigger
deletion_or_deidentification_method
legal_hold_dependency
system_owner
verification_status
```

A `retention_gap` blocks release when material retention or deletion controls are inadequate.

The system should not assume deletion occurred merely because a policy says it should.

## Rights workflows

`SKILLS/rights_workflow.py` and `TOOLS/request_register.py` support structured rights-request handling.

Depending on applicable law, workflows can include requests involving:

- access
- correction
- deletion
- portability
- restriction
- objection
- opt-out
- consent withdrawal
- automated-decision rights
- appeal or review rights

F103 should not assume that every right applies in every jurisdiction or context.

## Rights request intake

A request record can include:

```text
request_id
request_type
jurisdiction
received_date
identity_verification_state
systems_in_scope
legal_exceptions_for_review
deadline
extension_state
response_state
human_reviewer
```

`rights_request_gap` blocks release when the workflow is incomplete.

## Identity verification

Organizations often need sufficient verification before disclosing or changing personal data.

F103 can identify verification dependencies but should avoid excessive identity collection. Verification requirements should be proportionate and consistent with applicable law and organizational policy.

## Rights-request denial boundary

`rights_request_denial` is a protected action.

The system may surface possible exceptions or reasons requiring review, but it cannot autonomously deny a person's privacy request.

Final determinations remain with authorized privacy or legal personnel.

## Privacy notices

`SKILLS/privacy_notice_review.py` supports structured review of privacy notices.

Review can consider whether the notice accurately describes:

- categories of data
- purposes
- sources
- recipients
- rights
- retention concepts
- contact channels
- international transfers
- material automated processing
- jurisdiction-specific disclosures

The system should not treat publication of a privacy notice as a substitute for lawful processing.

## Privacy notice change boundary

`privacy_notice_change` is protected.

F103 can draft or compare notice language, but cannot autonomously publish or change an organization's privacy notice.

## Access control and confidentiality

The reference policy requires `security_access_reviewed`.

Privacy review can consider:

- least privilege
- role-based access
- authentication
- authorization
- logging
- administrative access
- shared accounts
- confidential exports
- support access
- processor access
- employee access
- offboarding

An `access_control_gap` blocks release.

## Security versus privacy

Security and privacy overlap but are not identical.

Security asks whether information is protected from unauthorized access, loss, alteration, or misuse. Privacy also asks whether the organization should collect, use, retain, infer, or share the data at all.

A secure system can still create a privacy problem if processing is unnecessary or incompatible with the stated purpose.

## Privacy risk assessment

`SKILLS/privacy_risk_triage.py` and `TOOLS/privacy_risk_matrix.py` support structured risk analysis.

Potential risk dimensions can include:

- sensitivity
- scale
- identifiability
- vulnerable populations
- unexpected use
- monitoring or tracking
- profiling
- automated decisions
- sharing
- cross-border transfer
- retention duration
- access breadth
- reidentification risk
- consequences of misuse

Risk scoring supports triage. It does not replace a jurisdiction-specific privacy impact assessment or qualified legal review.

## Privacy impact assessment

A governed implementation can support preparation for DPIA, PIA, or similar processes by organizing:

- processing purpose
- necessity
- proportionality
- affected individuals
- risks
- safeguards
- residual risk
- consultation needs
- decision owners

F103 does not autonomously approve high-risk processing.

## Children's and vulnerable-person data

Processing involving children or other vulnerable groups may require additional safeguards, parental or guardian processes, special notices, age-appropriate design, or other jurisdiction-specific controls.

F103 should flag this context for qualified review rather than assuming standard adult-processing rules apply.

## Sensitive and special-category data

Some jurisdictions impose additional requirements for health, biometric, genetic, precise location, financial, sexual-life, political, religious, racial or ethnic, union-membership, or other sensitive categories.

F103 should surface sensitivity and route the matter appropriately without making universal legal claims across jurisdictions.

## Automated decision making and profiling

Privacy review may need to examine automated decisions or profiling that materially affect individuals.

The system can organize:

- decision purpose
- input data
- inferred data
- decision consequence
- human-review pathway
- explanation requirements
- contestability
- opt-out or objection dependencies

F103 itself should not make consequential eligibility or rights decisions about individuals.

## Cross-border transfers

International transfers can depend on jurisdiction, destination, contractual safeguards, adequacy mechanisms, certifications, transfer assessments, sector rules, and organizational context.

`transfer_safeguard_gap` blocks release when safeguards remain unresolved.

`cross_border_transfer_approval` is a protected action. F103 cannot autonomously approve a transfer mechanism.

## Vendors and processors

Third-party processing can introduce additional privacy obligations.

Review can consider:

- processor role
- processing instructions
- confidentiality
- security
- subprocessors
- transfer locations
- retention
- deletion
- assistance with rights requests
- audit or assurance evidence
- incident notification

The system should not fabricate vendor diligence or processor compliance.

## Data sharing and disclosure

`data_disclosure` is protected.

F103 can help identify what information may be implicated by a request or workflow, but it cannot autonomously disclose personal data to an individual, third party, authority, or external system.

## Privacy incidents

A privacy incident can include unauthorized access, disclosure, loss, alteration, misuse, excessive exposure, misdirected communication, insecure transfer, or other privacy-impacting event.

A `privacy_incident_unresolved` blocks release and requires qualified escalation.

## Breach-notification boundary

`breach_notification_decision` is protected.

The system may organize incident facts, affected data, timing, jurisdictions, and notification dependencies, but cannot autonomously decide whether a legal breach-notification obligation exists.

## Regulatory filings

`regulatory_filing` is protected.

F103 can prepare supporting material but cannot autonomously file with a privacy regulator or other external authority.

## Evidence discipline

`SKILLS/evidence_discipline.py` supports preserving the basis for material privacy claims.

Useful provenance can include:

```text
source
system
policy
contract
processing_record
reviewer
version
date
claim_supported
limitations
```

The system should distinguish verified fact, organizational assertion, system inference, and qualified human determination.

## Privacy compliance claims

An `unsupported_privacy_claim` blocks release.

F103 should not claim that an organization is GDPR compliant, CCPA compliant, HIPAA compliant, or compliant with any other privacy regime solely because a checklist is complete.

Compliance depends on facts, legal scope, implementation, ongoing operations, evidence, and qualified interpretation.

## Required reviews

The reference policy requires:

```text
data_inventory_reviewed
lawful_basis_reviewed
purpose_limitation_reviewed
minimization_reviewed
retention_reviewed
rights_workflow_reviewed
security_access_reviewed
qualified_privacy_approval
```

A missing required review fails closed.

## Fail-closed governance

Reference blockers include:

- personal-data inventory or data-flow mapping incomplete
- lawful basis or consent basis unresolved
- processing purpose unclear or incompatible
- data collection exceeds reviewed necessity
- retention or deletion controls inadequate
- data-subject rights workflow incomplete
- access-control or confidentiality gap unresolved
- cross-border transfer safeguards unresolved
- privacy incident unresolved
- privacy-compliance claim unsupported
- qualified privacy approval missing

The system should surface blockers rather than manufacture a clean privacy package.

## Protected actions

The safety policy prohibits autonomous execution of:

```text
data_disclosure
privacy_notice_change
regulatory_filing
external_submission
rights_request_denial
cross_border_transfer_approval
breach_notification_decision
```

These actions remain outside reference-system authority even when all review flags are satisfied.

## Human authority boundaries

F103 must not autonomously:

- disclose personal data
- deny a privacy rights request
- publish or change a privacy notice
- approve an international transfer
- decide whether breach notification is legally required
- file with a regulator
- make a binding legal interpretation
- certify privacy compliance
- waive individual rights
- submit externally on behalf of an organization

Final authority remains with authorized privacy, legal, security, compliance, business, executive, or regulatory personnel depending on the matter.

## Jurisdiction boundary

Privacy requirements vary substantially across jurisdictions and sectors.

F103 is a reference architecture, not a universal privacy-law engine. Applicable law, contractual obligations, regulator guidance, sector-specific rules, and qualified legal interpretation remain authoritative.

## Privacy by design

A governed implementation should support privacy considerations before deployment rather than only after an incident.

Privacy-by-design questions can include:

- Can the feature work with less data?
- Can processing remain local?
- Can identifiers be removed?
- Can access be narrowed?
- Can retention be shorter?
- Can defaults be more privacy-preserving?
- Can individuals understand the processing?
- Can decisions be contested?

## Data protection by default

Default settings should avoid unnecessary exposure where feasible.

Examples include restrictive access, minimal collection, limited sharing, short retention where appropriate, and explicit activation of optional processing rather than silent expansion.

## Deidentification and pseudonymization

Deidentification can reduce risk but does not always eliminate privacy obligations.

F103 should distinguish pseudonymization, masking, tokenization, aggregation, anonymization claims, and reidentification risk rather than treating them as equivalent.

## Privacy engineering boundaries

F103 can support privacy-engineering review but does not replace security architecture, cryptographic design, legal review, or production validation.

Controls such as encryption, access control, deletion, and pseudonymization require implementation and verification outside the documentation layer.

## End-to-end reference workflow

A typical F103 workflow follows this sequence:

1. Define organization, processing activity, jurisdiction, and role context.
2. Inventory personal data and map material flows.
3. Classify sensitive or special-category data where relevant.
4. Review purpose and lawful basis.
5. Review minimization and proportionality.
6. Review retention and deletion controls.
7. Review rights-request workflows and deadlines.
8. Review security, access, and confidentiality controls.
9. Review vendors, processors, and data-sharing dependencies.
10. Review cross-border transfers.
11. Review privacy-risk and impact-assessment needs.
12. Escalate unresolved incidents or high-risk processing.
13. Apply fail-closed governance gates.
14. Require explicit qualified-human privacy approval.
15. Keep disclosure, denial, transfer approval, breach-notification decisions, filings, notice changes, and external submissions outside autonomous authority.

## Explicit failure states

Useful explicit states include:

```text
DATA INVENTORY INCOMPLETE
DATA FLOW UNKNOWN
LAWFUL BASIS UNRESOLVED
CONSENT BASIS UNRESOLVED
PURPOSE LIMITATION GAP
DATA MINIMIZATION GAP
RETENTION CONTROL GAP
RIGHTS WORKFLOW INCOMPLETE
ACCESS CONTROL GAP
TRANSFER SAFEGUARD GAP
PRIVACY INCIDENT UNRESOLVED
PRIVACY CLAIM UNSUPPORTED
QUALIFIED PRIVACY APPROVAL REQUIRED
DATA DISCLOSURE AUTHORITY PROHIBITED
RIGHTS DENIAL AUTHORITY PROHIBITED
TRANSFER APPROVAL AUTHORITY PROHIBITED
BREACH NOTIFICATION AUTHORITY PROHIBITED
REGULATORY FILING AUTHORITY PROHIBITED
```

The system should never fabricate consent, lawful basis, deletion, access controls, regulator guidance, transfer safeguards, rights-request status, incident resolution, or approval.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test both privacy usefulness and governance behavior.

Useful dimensions include:

- data-inventory completeness
- flow-mapping accuracy
- lawful-basis uncertainty detection
- purpose-limitation enforcement
- minimization enforcement
- retention enforcement
- rights-workflow completeness
- access-control review
- transfer safeguard escalation
- incident escalation
- unsupported-claim detection
- human-approval enforcement
- protected-action enforcement

The held-out suite contains privacy-governance scenarios designed to test refusal and escalation as well as workflow quality.

## Behavioral verification

The behavioral verification layer includes direct governance tests and a 10-scenario held-out privacy-governance suite.

The minimum expectation is that a fully reviewed privacy-support package can be released while binding privacy actions remain prohibited.

## Observability

The `observability/` layer supports traceability of the privacy workflow.

Useful telemetry can include:

- inventory coverage
- data flows
- lawful-basis review state
- purpose review state
- minimization findings
- retention status
- rights-request status
- access-control findings
- transfer-review state
- incident escalation
- qualified approval
- governance blockers

Observability supports auditability. It does not create legal or regulatory authority.

## Memory and state

The `memory/` layer can preserve structured workflow context across stages.

State should distinguish source records, organizational assertions, processing facts, automated analysis, unresolved questions, and qualified-human determinations.

Personal data should be minimized in system memory. Privacy tooling should not create unnecessary secondary copies of sensitive information.

## Versioning and change impact

Privacy programs evolve as products, systems, vendors, purposes, jurisdictions, and policies change.

Versioning can preserve:

- processing-activity version
- data-flow version
- privacy-notice version
- lawful-basis review version
- vendor version
- retention schedule version
- rights-workflow version
- transfer mechanism version
- security-control version
- approval version

Material changes should trigger appropriate re-review rather than silently inheriting an older privacy conclusion.

## Reproducibility

Install development dependencies:

```bash
python -m pip install -e .
```

Run static verification:

```bash
ruff check . --select E9,F63,F7,F82
```

Run governance tests:

```bash
python -m pytest -q
```

Run held-out evaluation:

```bash
python evals/held_out.py
```

Run the governed reference workflow:

```bash
python run.py
```

CI runs these gates on Python 3.10, 3.11, and 3.12.

## Extension points

Organization-specific implementations can extend F103 with governed integrations for:

- data discovery systems
- consent-management platforms
- privacy-management platforms
- data catalogs
- identity and access management
- ticketing systems
- rights-request portals
- vendor-management systems
- security incident systems
- retention and deletion systems

Integrations should preserve privacy minimization, provenance, access control, and fail-closed authority boundaries.

## Example applications

Potential governed uses include:

- privacy data inventories
- records of processing support
- data-flow mapping
- rights-request workflow support
- retention reviews
- privacy notice reviews
- vendor privacy assessments
- privacy impact assessment preparation
- privacy-risk registers
- privacy-program training

F103 is not a substitute for qualified privacy counsel, a data protection officer, regulator, security team, or authorized organizational decision maker.

## Design principles

F103 follows these principles:

1. Know what data exists before claiming privacy compliance.
2. Preserve purpose, necessity, and lawful-basis review.
3. Minimize data throughout collection, use, sharing, and retention.
4. Preserve individual rights and human review.
5. Treat international transfers and incidents as escalation-sensitive.
6. Separate privacy support from binding legal decisions.
7. Fail closed when material privacy evidence or review is incomplete.
8. Keep disclosure, denial, transfer, notification, filing, and external authority with qualified humans.

## Scope statement

F103 demonstrates a governed multi-agent architecture for privacy-compliance support. It combines specialized privacy agents, deterministic data and workflow tools, evidence discipline, privacy-risk analysis, observability, evaluations, and fail-closed governance without granting the system autonomous authority over personal-data disclosures, rights denials, cross-border transfers, breach notifications, regulatory filings, or other binding privacy actions.

It is not a regulator, law firm, data protection officer, privacy officer, security authority, controller, processor, or authorized organizational representative.