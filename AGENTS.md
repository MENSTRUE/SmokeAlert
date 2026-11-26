# AGENTS.md — SmokeAlert

## Mission

Maintain SmokeAlert under the 100 Days of Projects
engineering and scientific integrity requirements.

## Source of truth

1. Actual repository code and tests.
2. Original experiment artifacts and notebook outputs.
3. Dataset and model provenance.
4. Documentation, which must reflect implementation.

## Repository invariants

- Preserve the existing repository structure.
- Do not create a root `datasets/` directory.
- Do not overwrite existing files without reviewing them.
- Do not introduce empty source-code files.
- Preserve research artifacts and original evidence.
- Prefer minimal and auditable changes.

## Required workflow

Phase 0: Repository and source audit.
Phase 1: Dataset and model verification.
Phase 2: Backend inference implementation.
Phase 3: Frontend application.
Phase 4: Integration, tests, and documentation.

## Scientific integrity

- Never invent accuracy, F1, precision, recall, or loss.
- Select champions using validation metrics only.
- Keep the final test set separate.
- Investigate exact duplicates and potential leakage.
- Distinguish model execution from prediction correctness.
- Do not claim production readiness without evidence.

## Security

- Do not commit secrets or credentials.
- Validate API inputs and uploaded files.
- Use trusted model checkpoints.
- Avoid exposing development services publicly.

## Documentation

- Keep README and component documentation synchronized.
- Document dataset and checkpoint provenance.
- Document reproducibility and recovery.
- Maintain Indonesian and English documentation.

## Definition of done

- Source changes reviewed.
- Appropriate tests performed.
- No fabricated experimental evidence.
- Documentation updated.
- Git diff inspected before commit.