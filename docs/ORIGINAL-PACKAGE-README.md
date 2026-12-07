# Historical package documentation

Retained unchanged text below; its earlier publication status is historical, not current approval state.

# P091: AI-Powered Search Engine

Portable local Python API package. Accepted method: Search owned corpus and compare lexical baseline before semantic additions.

## Run
Requires Python 3.10+ standard library; SQLite FTS5 is required for retrieval packages. No pip dependencies, downloads, model inference, server, network or accounts. Tested runtime is recorded in the packaging evidence, not a claim of every Python version tested.
From this package directory:

```sh
python -B -m unittest test_lexical test_metrics -v
python -B -c "exec(open('example.py.txt', encoding='utf-8').read())"
```

The second command is a tested Python API invocation, not a fabricated CLI. Only its own retained synthetic fixtures are read. Retrieval examples use in-memory SQLite. For the P096 persistence test only, set TEMP/TMP/TMPDIR to a managed disposable directory before running; the unique test store is removed on completion. Never point this educational API at real customer data or existing databases.

## Scope and origin
P091 uses the original lexical-only snapshot, renamed retrieval.py without changing bytes. P076, P096 and P055 each carry byte-identical copies of the later shared retrieval.Store engine. They are distinct packaged workflows, NOT independently trained models or custom UIs.

No semantic search model, free-form generation, training, production authentication, real-ticket integration, or send capability is claimed. ACL principal strings are caller-supplied fixture labels, not authenticated identities. Answers are exact full-document extracts with current version/hash/span citations. Validation receipts are process-local, not durable signed attestations. P075 only parses inert seeded vulnerable source and must NEVER import or execute review-source.txt; findings are narrow static patterns, not exploitability certification.

CRITERIA.json preserves the original method, metrics, acceptance test labels and threshold policy. corpus.json (where present) retains the frozen thresholds and synthetic query/answer/refusal fixtures verbatim. A local synthetic rerun is not new independent quality evidence or a changed original acceptance count. No unrelated family scoring or private oracle is included.

## Provenance and rights
SOURCE-PROVENANCE.json records the exact copied allowlist, source hashes and any test-only relocation. MANIFEST.json lists every package file other than itself. The existing LICENSE bytes/notices are retained verbatim, including its synthetic-fixture notice; this is not a new licence or proof of component ownership. Redistribution/ownership clearance remains UNKNOWN_NOT_CLEARED. GitHub identity/authentication, visibility and licence approval remain unanswered. Nothing has been uploaded or published.
