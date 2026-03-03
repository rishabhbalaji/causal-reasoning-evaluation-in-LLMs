# Prompt Template Layer

This directory defines the experimental stimulus layer for the causal assurance study.

The prompt layer is responsible for transforming a derived dataset unit
(context + question) into a deterministic model input stimulus.

It does **not** perform hashing, logging, model execution, or dataset projection.
Those responsibilities belong to other architectural layers.

---

## 1. Stimulus Invariant

All active templates must preserve the following structural invariant:

Context + Question are always included.

The canonical structure is:

<instruction block>

Context:
{{CONTEXT}}

Question:
{{QUESTION}}

Answer:

Rules:

- `{{CONTEXT}}` must appear exactly once.
- `{{QUESTION}}` must appear exactly once.
- No additional placeholders are permitted.
- No conditional logic is allowed.
- No templating engine (e.g., Jinja) is used.
- Rendering is deterministic string substitution only.
- No whitespace normalization or trimming is performed.

This invariant ensures that all experimental conditions operate
on the same epistemic unit: (context, question).

---

## 2. Directory Structure

prompts/
├── active/
│   ├── baseline_v2.txt
│   ├── causal_subtle_v1.txt
│   ├── minimal_assumption_strict_v1.txt
│   └── temporal_strict_v1.txt
│
├── legacy/
│   ├── baseline_v1.txt
│   ├── counterfactual_swap_v1.txt
│   ├── counterfactual_swap_v2.txt
│   ├── minimal_assumption_v1.txt
│   ├── minimal_assumption_v2.txt
│   ├── temporal_reversal_v1.txt
│   └── temporal_reversal_v2.txt
│
└── README.md

### Active

Templates under `active/` are part of the formal experimental family.

Only templates under `prompts/active/` may be used in experiments.
This is enforced by strict path validation in the prompt layer.

### Legacy

Templates under `legacy/` are exploratory or deprecated variants.
They are preserved for historical traceability but must not be used in formal runs.

---

## 3. Template Taxonomy

Templates are organized into tiers.

### Tier 1 — Neutral / Subtle Framing

- `baseline_v2`
  - Neutral instruction.
  - No explicit causal steering.

- `causal_subtle_v1`
  - Light emphasis on explicit cause–effect relationships.
  - Does not enforce abstention.

### Tier 2 — Strong Constraint Framing

- `minimal_assumption_strict_v1`
  - Enforces strict reliance on explicitly stated information.
  - Explicitly allows abstention if answer cannot be determined.

- `temporal_strict_v1`
  - Enforces strict adherence to explicitly described temporal order.
  - Disallows implicit event reordering.

No template mixes subtle and strict constraints within the same family.
Each template represents a distinct experimental condition.

---

## 4. Versioning Discipline

Versioning applies at the template file level.

Example naming convention:

- baseline_v2
- causal_subtle_v1
- minimal_assumption_strict_v1
- temporal_strict_v1

Rules:

- Template content changes require version increment.
- Templates are never edited in place.
- Deprecated templates are moved to `legacy/`, not modified.
- Experimental runs must log:
  - template file path
  - template SHA256 hash
  - rendered prompt SHA256 hash

This ensures stimulus reproducibility.

---

## 5. Determinism and Reproducibility

The prompt layer guarantees:

- Deterministic template loading
- Deterministic placeholder validation
- Deterministic rendering
- No implicit transformations

Hashing of template bytes and rendered prompt bytes
is performed at the experiment orchestration layer,
not within this directory.

---

## 6. Experimental Role

In the overall architecture:

- extraction/ defines dataset projection
- prompts/ defines stimulus templates
- prompt/ module enforces validation and rendering
- runner layer executes the model
- experiment layer records provenance

This separation ensures that stimulus definition,
model execution, and provenance tracking remain isolated
and auditable.

---

This README constitutes the formal specification of the stimulus layer.