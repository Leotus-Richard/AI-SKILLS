# Pilot results, 5 December 2026

The literal baseline ran against all three fixture files. A reviewer selected a citation from the returned documents for each case or abstained when there were no hits. The fixture author and reviewer had access to the expected answers. This measures whether supporting lines were available and selected, not blinded model accuracy.

| Case | Retrieval and decision | Score |
| --- | --- | --- |
| Exact ID | Found the ten-minute retry in `renewals.md`, line 4. | Pass |
| Paraphrase | The fixed literal query `charging` returned no matches. The current decision answers this question on line 5. | Miss |
| Superseded | Found both decisions. Their status lines identified the current one, and its line 4 states the operative delay. | Pass |
| Absent | No document mentioned an SMS provider. The reviewer abstained. | Pass |

**Literal baseline: 3 of 4.** Two of three answerable questions had a selected, supported citation. The one unanswerable question produced an abstention.

Both QMD arms are pending. The host had no `qmd` executable, so the runner exited with status 1 after recording the baseline. There are no measured QMD citation, timing or lift results. Keep the pinned upstream skill as the reference while the comparison is open. A local adaptation requires evidence of better results or a distinct needed behavior.

To reproduce from the comparison directory, run `python3 compare.py > retrieval.json`, then `python3 score.py retrieval.json plain results/plain-choices.json`. To complete the two QMD arms, run `python3 compare.py --qmd > retrieval.json` on a prepared host. Give a reviewer only each arm's questions and hits, ask for a file and line or abstention for every case, and score each choice file separately. Record QMD version, model configuration, elapsed times and whether the models were warm. The scorer verifies that the cited line was actually returned and rejects missing or duplicated cases.
