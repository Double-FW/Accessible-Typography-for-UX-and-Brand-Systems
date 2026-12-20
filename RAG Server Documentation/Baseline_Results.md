# Retrieval baseline — Accessible-Typography-for-UX-and-Brand-Systems

Source pin: `12b23c2231a9da037e6ec8bfb5798d054c302c31`. 1 selected sources, 39 chunks in 1 compressed JSONL shard(s); 0 soft-target oversize chunks retained intact, 0 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five chunk-hit floor: 26/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 92.9% | 92.9% | 92.9% | 0.736 | 85.7% |
| fielded_lexical | 78.6% | 78.6% | 78.6% | 0.587 | 57.1% |
| lexical_fusion | 92.9% | 92.9% | 92.9% | 0.707 | 85.7% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 87.5% | 62.5% | 37.5% | 0.601 | 25.0% |
| fielded_lexical | 87.5% | 62.5% | 37.5% | 0.575 | 0.0% |
| lexical_fusion | 100.0% | 62.5% | 25.0% | 0.675 | 0.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

Observed floors are regression diagnostics, not targets or release criteria. The public challenge set is small. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, actual abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.

Environment: Python 3.12 and PyYAML 6.0.3. Existing repository tests run independently; only synthetic fixtures and local preview/export checks, no real publication.
