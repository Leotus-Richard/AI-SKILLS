# QMD retrieval comparison

These three fictional decision records distinguish exact lookup, paraphrased intent, conflicting historical guidance, and a question the corpus cannot answer. Use only `corpus/` as the indexed collection. `cases.json` holds the questions, fixed queries and expected citations for scoring. Keep expected answers outside the collection and out of any answering model's context.

Run `python3 compare.py` from this directory for the case-insensitive literal baseline. Add `--qmd` on a host with QMD 2.9.0 and its local models available. The runner creates a disposable config and SQLite index, indexes only the three fixtures, runs `qmd embed`, and fetches each hit with `qmd get`. Model setup may download missing files, so pre-provision them for an offline comparison. A failed QMD run returns a nonzero status and the plain baseline.

The corrected archive arm tries lexical retrieval followed by structured query on zero hits. The upstream arm selects lexical search for the exact identifier and structured search for the remaining questions. These fixed policies let a reviewer inspect the difference under identical inputs. They approximate skill instructions that also allow judgment about weak hits. Elapsed times include document retrieval and exclude indexing. Use repeated, counterbalanced runs for latency comparisons.

For each workflow record its version, query, retrieved paths, elapsed time, and either a source passage with its filename and line or an explicit abstention. A historical document may be relevant while still giving the wrong answer. Score the returned citation and abstention separately from whether the correct file appeared among the hits.

The comparison targets QMD package 2.9.0 at commit `335195b753096a232a6a0171ec9c1e11f0d51719`. The user-supplied `qmd-local-search` workflow calls for lexical search first. The upstream skill uses an exact lookup for identifiers and a structured query for conceptual questions. Both require opening the source. [Pinned upstream skill](https://github.com/Leotus-Richard/qmd/blob/335195b753096a232a6a0171ec9c1e11f0d51719/skills/qmd/SKILL.md)
