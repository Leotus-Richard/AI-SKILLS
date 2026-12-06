# Retrieval pilot, 5 December 2026

Both QMD retrieval policies supplied enough evidence for the reviewer to score **4/4**. Literal search scored **3/4**. The difference came from a question phrased differently from its source. These cases support using the pinned upstream skill. They provide no measured advantage for maintaining a separate AI-SKILLS adaptation.

| Case | Literal search | Corrected archive policy | Upstream policy |
| --- | --- | --- | --- |
| Exact decision ID | Returned the active document | Returned the active document | Returned the active document |
| Paraphrased question about a failed charge | Zero hits | Lexical search missed; structured search ranked the active document first | Structured search ranked the active document first |
| Current renewal delay | Returned both decisions | Ranked the historical decision first | Ranked the active decision first |
| Absent SMS provider decision | Zero hits | Returned three documents without a supporting passage | Returned three documents without a supporting passage |

For the first and third questions, the reviewer cited `renewals.md` line 4. For the paraphrase, both QMD policies returned line 5, which names the billing specialist. For the SMS question, the reviewer abstained in all three arms. QMD returned candidates even for that unanswerable question, so source inspection mattered. The reviewer knew the expected answers. These scores measure the selected citations on this three-document fixture. Agent routing and blinded answer quality remain unmeasured.

The run used QMD 2.9.0 built at `335195b753096a232a6a0171ec9c1e11f0d51719`, Node 24.22.3, and QMD's local embeddinggemma-300M-Q8_0 and Qwen3-Reranker-0.6B-Q8_0 models. The index and model cache started empty. The corrected archive policy ran first and fetched the reranker on its first structured query. Setup order and cache reuse affect the individual timings. [Recorded queries, retrieved documents and timings](retrieval.json)

To verify the recorded scores from the comparison directory, run:

```sh
python3 score.py results/retrieval.json plain results/plain-choices.json
python3 score.py results/retrieval.json archive_corrected results/qmd-choices.json
python3 score.py results/retrieval.json upstream results/qmd-choices.json
```

Both QMD policies yielded the same citation choices. To repeat retrieval with a fresh temporary index, run `python3 compare.py --qmd` on a host with the pinned QMD build. For a stronger adoption decision, use held-out cases from a real corpus and a reviewer blinded to the expected answers.
