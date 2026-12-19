# PolicyPilot: an HR policy assistant that stays correct when policies change

Reference implementation built on synthetic documents from a fictional company. No client data was used.

## The problem

HR teams answer the same policy questions again and again. Policies get amended by circulars, so a chatbot that retrieves the original handbook text gives confident, outdated answers: "10 days of paternity leave" when the current rule is 15.

## What I built

- Question answering over policy documents, with a source cited for every claim
- Amendment handling: a circular overrides an older policy only from its effective date, and that date logic runs in code, not in the prompt
- Refusal when the documents do not cover the question
- An evaluation harness with a fixed test set, plus automated tests that need no API key

## How it works

![Architecture](images/rag_architecture.png)

Documents are tagged as policy or circular, split at their headings, embedded and stored in a local vector database. For each question the top 5 chunks are retrieved, circulars are labelled `IN EFFECT` or `NOT YET EFFECTIVE`, and the model answers only from the labelled sources.

## Decisions that mattered

1. **Split by section, not by size.** Fixed-size chunks can separate a circular's heading and effective date from its rule. Splitting at headings keeps them together.
2. **Document title and type in every chunk.** The embedding model only sees text, so a chunk titled "5. Public holidays" needs to say which policy it belongs to.
3. **Date logic in code.** With dates left to the model, a small model treated a circular effective in April 2026 as upcoming when asked in December 2026. Computing the status in Python and passing it as a label fixed this, confirmed on the real model.
4. **Citations and refusal.** Every claim cites a numbered source, and questions the documents do not cover get a fixed "I don't have that information" reply.

## How quality was measured

- **Test set:** 25 questions across six categories: lookup, paraphrased, multi-chunk, conditional, conflict (a circular overrides a policy) and out-of-scope. Each question lists evidence phrases that must be retrieved and facts the answer must contain.
- **Retrieval:** a question counts as a hit when all of its evidence appears in the top k chunks. Three chunking strategies were compared on the same questions.
- **Baseline results (first prompt):** retrieval hit@5 was 95% (18 of 19) for all three strategies. hit@3 rose from 79% to 89% to 95% moving from fixed-size chunks to section chunks to section chunks with the title added. With 19 questions, each is worth about 5 points, so these differences are small.
- **Answers:** 18 of 22 passed (82%).

| Failure                                                                 | Cause                                    | Stage      |
| ----------------------------------------------------------------------- | ---------------------------------------- | ---------- |
| Wrong hotel limit for Pune                                              | Misread a city list in a retrieved chunk | Generation |
| Refused a sick leave vs paternity comparison                            | Only one of the two topics was retrieved | Retrieval  |
| Refused when the user had 8 months of service and the rule needs 1 year | Prompt too strict about refusing         | Prompt     |
| Late expense claim answer left out the approval exception               | Incomplete answer                        | Generation |

- **After fixes:** After revising the prompt, 23 of 25 questions passed (92%). All 6 out-of-scope questions were still refused correctly, and no question that passed before failed. I used these same 25 questions while improving the prompt, so this number is likely optimistic and a fresh question set would give a fairer figure. Two failures remain: one question spanning two topics where retrieval returned only one, and one conditional question.

## Limitations

- Synthetic data and a small corpus (6 documents, 53 chunks). Differences between chunking strategies are within noise at this size.
- Documents are markdown. Other formats such as PDF are extensions to build and test.
- Question text is sent to the OpenAI API. Options for stricter data handling can be discussed per project.

## What I would do with your documents

1. Collect 20 to 30 real questions from your team and agree what a correct answer looks like.
2. Ingest your documents and tag anything that overrides or expires.
3. Measure on your questions, then fix the failures one at a time.
4. Hand over the code, README, test set and a short walkthrough video.

## Stack

Python, LangChain, OpenAI embeddings and chat model, ChromaDB, Streamlit, pytest, uv.

## Links

- Code: [github.com/itsmegahoi/policy-pilot-rag](https://github.com/itsmegahoi/policy-pilot-rag)
- Demo video: [[video link]]
