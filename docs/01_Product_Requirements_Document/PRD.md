Product Requirements Document (PRD v2)
MAHA-GR ALIGN
AI-powered Government Resolution Drafting & Validation Platform
1. Vision

MAHA-GR ALIGN is an AI-powered drafting assistant that helps Maharashtra Government officers create legally compliant Government Resolutions (GRs).

Unlike a chatbot, the system understands existing Government Resolutions, legal references, templates, and departmental practices before generating or validating a draft.

The objective is to reduce drafting time while ensuring legal consistency and preventing policy conflicts.

2. Problem Statement

Government Resolution drafting is currently manual.

Officers must

search hundreds of previous GRs
follow official drafting templates
maintain bilingual legal terminology
ensure references are correct
avoid conflicts with existing policies

This process is time-consuming and error-prone.

3. Primary Objective

Generate Government Resolutions that

follow the official Maharashtra GR template
reuse legally relevant clauses
reference valid previous GRs
avoid conflicts with existing Government Resolutions
maintain bilingual legal consistency
are ready for administrative review
4. Core Features
Feature 1 — Intelligent GR Drafting

Input

Department
Subject
Objective
Applicable Acts
Previous GR references (optional)

Output

Complete Government Resolution following the official format.

Feature 2 — GR Validator

Validate a draft for

Template compliance
Reference correctness
Cross-department conflicts
Marathi-English terminology consistency

Output

Template               100%

References              95%

Conflict Check          100%

Language Quality        92%

Overall                 96%
Feature 3 — Similar GR Explorer

Search semantically.

Input

Scholarship for Tribal Students

Output

Similar GRs
Similar clauses
Related departments
Applicable Acts
Feature 4 — Conflict Analyzer

Upload an existing or newly drafted GR.

Output

conflicting clauses
affected departments
superseded policies
severity
suggested corrections
5. Internal Intelligence Engine
PDF
 │
 ▼
Parser
 │
 ▼
Preprocessor
 │
 ▼
Structure Detector
 │
 ▼
Knowledge Object Builder
 │
 ▼
Reference Extractor
 │
 ▼
Clause Extractor
 │
 ▼
Entity Extractor
 │
 ▼
Translation Engine
 │
 ▼
Embedding Engine
 │
 ▼
Vector Database
 │
 ▼
Hybrid Retrieval
 │
 ▼
Rule Engine
6. Government Knowledge Object (GKO)

Every GR becomes a structured object.

GovernmentKnowledgeObject(

    gr_number,

    department,

    subject,

    issue_date,

    references,

    acts,

    clauses,

    entities,

    sections,

    original_marathi,

    english_translation,

    embeddings
)

This becomes the central data model used by every feature.

7. Rule Engine

The Rule Engine performs deterministic validation.

Modules

Template Validator
Conflict Checker
Reference Validator
Language Validator

The LLM explains findings rather than discovering them from scratch.

8. AI Layer

The LLM is responsible for

drafting
summarization
explanation
legal reasoning
suggestions

The LLM never replaces deterministic validation.

9. Success Criteria

The system should successfully

Draft a new Government Resolution
Detect policy conflicts
Validate references
Suggest similar GRs
Produce bilingual legally aligned output
Generate an approval readiness report
10. MVP

For the hackathon, the MVP consists of:

✅ GR Drafting Assistant
✅ Template Validator
✅ Conflict Detection
✅ Similar GR Search

Everything else is a supporting engine.

🚀 Now, let's continue implementation

I want to make one small change to our preprocessing plan.

Earlier, we created a single DocumentCleaner. I think we should redesign preprocessing now, before it grows.

Instead of this:

DocumentCleaner

I propose this pipeline:

Preprocessing Pipeline

Raw Document
      │
      ▼
WhitespaceCleaner
      │
      ▼
UnicodeNormalizer
      │
      ▼
HeaderFooterCleaner
      │
      ▼
NoiseCleaner
      │
      ▼
QualityAnalyzer
      │
      ▼
CleanDocument

Each stage does exactly one thing.

This makes testing much easier.

For example:

tests/

test_whitespace.py

test_unicode.py

test_headers.py

instead of testing one huge clean() method.

I think this is the next milestone

Rather than continuing with the current DocumentCleaner, I'd like us to refactor preprocessing into a pipeline framework.

We'll build:

backend/intelligence/preprocess/

base.py
pipeline.py

cleaners/
    whitespace.py
    unicode.py
    headers.py
    noise.py

This will become one of the strongest parts of your architecture because every future document—Marathi or English—will pass through the same modular preprocessing pipeline before structure detection.

I think this is the right place to continue, because everything after this (structure detection, knowledge object building, conflict detection, drafting) depends on having clean, consistently processed text.