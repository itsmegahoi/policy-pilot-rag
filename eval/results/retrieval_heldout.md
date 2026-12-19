## Retrieval (10 questions with evidence)

| Strategy | Chunks | hit@1 | hit@3 | hit@5 | hit@8 | hit@10 | MRR |
|---|---|---|---|---|---|---|---|
| recursive_500 | 42 | 50% | 90% | 100% | 100% | 100% | 0.72 |
| header_plain | 53 | 60% | 90% | 100% | 100% | 100% | 0.77 |
| header_prefixed | 53 | 60% | 90% | 90% | 100% | 100% | 0.75 |

### hit@5 by category

| Category | Questions | recursive_500 hit@5 | header_plain hit@5 | header_prefixed hit@5 |
|---|---|---|---|---|
| lookup | 2 | 100% | 100% | 100% |
| paraphrased | 3 | 100% | 100% | 67% |
| multi_chunk | 1 | 100% | 100% | 100% |
| conditional | 2 | 100% | 100% | 100% |
| conflict | 2 | 100% | 100% | 100% |

### Misses for header_prefixed (top 5)

- H05 (paraphrased): I want to take freelance work on weekends. What do I need to do first?
  not found in top 5: ['requires prior written approval from the department head and HR']
  retrieved: 02_work_from_home_policy.md | 2. Ad hoc work from home; 02_work_from_home_policy.md | 3. Work From Anywhere (WFA); 02_work_from_home_policy.md | 4. Remote-first roles; 02_work_from_home_policy.md | 5. Equipment and allowance; 01_leave_policy.md | 7. Leave on weekends and holidays

### How to read this

- **recursive_500:** fixed 500-character chunks with 100 overlap (the first version)
- **header_plain:** split at headings, no title added to the chunk text
- **header_prefixed:** split at headings, document title and type added to each chunk (current pipeline)
- **hit@k:** share of questions where all evidence phrases appear in the top k chunks
- **MRR:** mean of 1 / (rank at which all evidence has been retrieved), searching the top 10
- Out-of-scope questions have no evidence and are excluded from retrieval metrics
