## Retrieval (19 questions with evidence)

| Strategy | Chunks | hit@1 | hit@3 | hit@5 | hit@8 | hit@10 | MRR |
|---|---|---|---|---|---|---|---|
| recursive_500 | 42 | 47% | 79% | 95% | 95% | 100% | 0.67 |
| header_plain | 53 | 47% | 89% | 95% | 100% | 100% | 0.69 |
| header_prefixed | 53 | 47% | 95% | 95% | 95% | 95% | 0.68 |

### hit@5 by category

| Category | Questions | recursive_500 hit@5 | header_plain hit@5 | header_prefixed hit@5 |
|---|---|---|---|---|
| lookup | 4 | 100% | 100% | 100% |
| paraphrased | 3 | 67% | 67% | 100% |
| multi_chunk | 3 | 100% | 100% | 67% |
| conditional | 2 | 100% | 100% | 100% |
| conflict | 7 | 100% | 100% | 100% |

### Misses for header_prefixed (top 5)

- Q08 (multi_chunk): Compare the annual sick leave allowance with the paternity leave entitlement.
  not found in top 5: ['12 days of Sick Leave per leave year']
  retrieved: 06_policy_updates_2026.md | Circular HR-2026-18: Paternity leave; 05_maternity_paternity_policy.md | 7. Job protection and pay; 05_maternity_paternity_policy.md | 5. Paternity leave; 05_maternity_paternity_policy.md | 8. Medical bonus; 05_maternity_paternity_policy.md | 1. Maternity leave

### How to read this

- **recursive_500:** fixed 500-character chunks with 100 overlap (the first version)
- **header_plain:** split at headings, no title added to the chunk text
- **header_prefixed:** split at headings, document title and type added to each chunk (current pipeline)
- **hit@k:** share of questions where all evidence phrases appear in the top k chunks
- **MRR:** mean of 1 / (rank at which all evidence has been retrieved), searching the top 10
- Out-of-scope questions have no evidence and are excluded from retrieval metrics
