# Codebase Memory evaluations

[cases.json](cases.json) covers discovery order, direct-read routing, canonical
project selection, incomplete coverage, watch registration, query selection, snapshot comparisons, and
authorization boundaries. Supply each request and context to the evaluator;
keep the criteria separate when testing generated behavior.

Record actual tool actions and answers, then grade each criterion. Manual review
of the skill can establish that instructions address a case; it cannot establish
automatic model selection or compliance. Compare baseline and candidate under
the same model, settings, and requests when making a behavioral comparison.

[qualification.json](qualification.json) distinguishes instruction review,
native checks and client discovery. For 0.13.0, start a long-lived MCP client
in a non-Git workspace below a private home with isolated cache and runtime
directories. Explicitly index a disposable Git child with persistence off.
Match its canonical root, check registration and wait for a Git scan before
renaming a symbol. Confirm the new name replaces the old one, then restore
and verify the inverse without manual indexing. Record unwatched outcomes
separately. Close the client and remove only the isolated test tree.

Keep raw logs, local paths, credentials, and private repository snippets outside
this repository. Retain sanitized observations and exact source/deployment hashes.
Neither successful discovery nor native tool behavior proves that a model loaded
and followed the skill. Independent model-routing and behavioral comparisons
have not been run for this adaptation.
