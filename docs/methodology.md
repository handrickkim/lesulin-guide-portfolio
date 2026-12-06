# Data quality, annotation and service validation

## Team data and preprocessing
The team dataset contained 10 creators, 1,541 videos, 1,505 restaurants and 273,863 unique comments (November 19 snapshot). Restaurant candidates were verified against Kakao Local search using category, normalized name and region checks. Seven duplicate restaurant pairs were resolved using name and proximity criteria (350 m). My role included filtering, deduplication and place verification; the dataset scale is a team result.

## Annotation and evaluation
The 196-comment development set was separate from the independent evaluation. The team drew 100 comments stratified by rule output; 10 ambiguous items were excluded, leaving 90 (47 rule-positive, 43 rule-negative). I led the three-member annotation team, labeled 30 and reviewed all 90 labels for consistency and quality. All three methods were scored against the same human ground truth. Rules, prompts and routing were frozen before evaluation. No inter-annotator agreement statistic is documented.

| Method | TP | FP | FN | TN | F1 |
|---|---:|---:|---:|---:|---:|
| Rules | 40 | 7 | 2 | 41 | 89.9% |
| LLM-only | 34 | 1 | 8 | 47 | 88.3% |
| Hybrid | 39 | 3 | 3 | 45 | 92.9% |

The hybrid routed 18 of 90 comments to the LLM, compared with 90 for LLM-only; measured API cost was $0.12 versus $0.56. The 3-point F1 gain over rules was not significance-tested. These are sample-level team results, not population-wide accuracy or verified visits.

## Service validation
I manually reviewed the live service from a user's perspective, checking restaurant address/location accuracy, displayed data, page functionality and usability. I reported issues and suggested improvements to developers. No bug counts, fixes or development ownership are claimed.

## References
[Team repository](https://github.com/dlwogud/lesulin-guide) · [Live service](https://lesulin-guide.vercel.app/). Source: supplied public-safe CV and portfolio evidence.
