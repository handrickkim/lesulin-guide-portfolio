# Lesulin Guide — Restaurant Visit-Mention Analysis

Fall 2026 | Undergraduate capstone | Six-member team

[Team repository](https://github.com/dlwogud/lesulin-guide) · [Live service](https://lesulin-guide.vercel.app/)

## Portfolio highlights
Data annotation leadership, data cleaning and entity resolution, ground-truth quality assurance, and manual service validation. The team hybrid classifier achieved F1 92.9% on a stratified 90-comment evaluation sample, with 80% fewer LLM calls and approximately 79% lower API cost versus LLM-only. These are team evaluation results, not individual model-development claims.

## My contributions
- Led the three-member annotation team, personally labeling 30 of 90 held-out comments and reviewing all 90 labels for quality and consistency.
- Cleaned, filtered and place-verified restaurant and comment data using Kakao Local API; resolved seven duplicate restaurant pairs.
- Reviewed the live service for location, address, data and usability issues and provided feedback to developers.

## Personal vs team attribution
| Item | Personal | Team |
|---|:--:|:--:|
| Filtering, deduplication, place verification of restaurant/comment data | ✔ | |
| Annotation team (3 members): leadership, 30 of 90 labels, final review of all 90 | ✔ | |
| Live-service review and feedback to developers (no fixes) | ✔ | |
| Dataset scale (273,863 comments, 1,505 restaurants) | | ✔ |
| Rule/LLM/hybrid classifier design, prompts, routing, evaluation results | | ✔ |
| Backend, frontend, deployment | | ✔ (not my work) |

## Team methodology
The team linked restaurants featured by food YouTubers to comments mentioning visits. The dataset contained 273,863 unique comments and 1,505 restaurants. A hybrid classifier routes ambiguous comments to an LLM while retaining rule-based decisions otherwise. The 90-comment held-out evaluation was separate from 196 development comments.

| Method | Precision | Recall | F1 |
|---|---:|---:|---:|
| Rules | 85.1% | 95.2% | 89.9% |
| LLM-only | 97.1% | 81.0% | 88.3% |
| Hybrid | 92.9% | 92.9% | 92.9% |

The hybrid used 80% fewer LLM calls and about 79% lower API cost on the evaluation sample. It was applied to 16 restaurants. These are team results, not individual model development claims.

## Verification
`python3 -m unittest tests/verify_metrics.py` recomputes precision/recall/F1 and the 80% / 79% savings from the published confusion matrices (documentation consistency check only; no classifier or raw data is re-run).

## Limitations
The F1 scores are for a stratified 90-comment sample, not the full dataset. No significance test or verified actual visits are claimed. This portfolio documents my contribution; implementation is in the team repository.

## Detailed portfolio evidence
![Classifier comparison](assets/classifier-comparison.svg)

[Data preprocessing, annotation and service validation](docs/methodology.md)
