# Find knowledge and verify freshness

The reference index helps locate a term, task or document and choose
the next reference. The [knowledge map](knowledge-map.md) shows how these
results fit with the human guide, procedures and scenario cards. Read the returned files before making a decision. A match is
neither execution permission nor proof that a hosted feature is available.

## Choose what to read

1. Start with the requested outcome or unknown term. Use `--kind task` for a
   workflow, `--kind term` for vocabulary, or `--kind document` for a chapter.
2. Run `scripts/lookup.py` from the skill directory. The script also works from
   another directory when invoked using the caller's resolved script location.
3. Inspect the returned stable IDs, explanations, related terms and `read` paths.
   Paths are relative to the installed skill, not the current working directory.
   Stable IDs are identifiers, not paths;
   use the returned `read` paths in `references/`.
4. Open the returned `read` paths that apply to the question, including their
   prerequisites. Choose a focused card for a matching symptom and its linked
   procedure for broader context; do not load every chapter by default.
5. If no match is returned, simplify the query or use the entrypoint's route
   table and the [knowledge index](INDEX.md). Do not guess a missing API,
   silently switch protocols or claim that absent results prove a feature absent.

```bash
python3 scripts/lookup.py "service account" --kind term --limit 3
python3 scripts/lookup.py "publish an agent" --kind task --limit 3
python3 scripts/lookup.py --id term.installation
```

Results use JSON with `status`, `package_version`, `freshness` and `matches`.
Each match supplies an ID, kind, brief summary and `read` paths. `source_ids` map
to public verification entry points in `references/index.json`; they do not attest
that a live source was fetched or that every sentence appears at that URL.
Search is deterministic English keyword/alias matching, not semantic search.
`score` is a ranking weight, not confidence or evidence quality.

## Invocation version check

Before task lookup in each independent invocation, run `python3 scripts/update_skill.py check --installed . --startup` from the skill directory. The [source configuration and status guide](../README.md#check-the-version-on-each-use) explains the installed and latest version fields, private provider configuration, five-second online budget and unavailable-source behavior. Reuse the result within that invocation. A newer version is a notification; local files are replaced only through the separate reviewed update procedure.

## Preserve version and source boundaries

This package targets SDK 2.x/A2A. Requests with a different `--sdk-major` return
`incompatible`, without presenting a 2.x procedure as a migration result.
Legacy terminology can still be looked up with the default target to understand
why a separate migration is required.

The index validates bundled document hashes. Missing, changed or symbolic-linked
resources cause refusal. Restore a reviewed complete package or follow
[the update procedure](../README.md#update-the-skill); do not edit generated index hashes merely
to suppress an error. Hash matching proves local consistency, not online freshness.

Before version-sensitive work, check the actual SDK/CLI version and the applicable
public source. SDK API behavior belongs to the matching SDK documentation/source;
CLI commands belong to the matching CLI help/documentation. Target permissions,
installed versions and available features require authorized target readback.
If sources conflict or cannot be reached, state the unresolved requirement.

## Keep the package consistent

The glossary and lookup index are generated together with the documents they
reference. Update the complete reviewed package using [README.md#update-the-skill](../README.md#update-the-skill).
Do not edit index hashes to make an altered or missing document pass a check.
For a content correction, report the affected topic and expected change to the
package maintainer without including credentials or private records.

## Search by a concrete symptom

```bash
python3 scripts/lookup.py "document indexed but no results" --kind task --limit 1
python3 scripts/lookup.py "429 job polling" --kind task --limit 1
python3 scripts/lookup.py "run status complete but failed" --kind task --limit 1
```

The focused cards distinguish setup, evidence, recovery and the result to verify. Open all returned `read` paths when a question spans Studio and a hosted caller. An unrecognized phrase still needs the knowledge index or a simpler query; this lookup does not infer a diagnosis.
