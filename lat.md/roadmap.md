# Development roadmap

Use [[status|current work]] for the latest recorded stage. Keep editorial usefulness, timing and source fidelity separate.

## Reduce rewriting

The [[experiments/exp-0022|completed ratings]] favor concise standalone statements for the same source selections. Test whether adding passages selected only by position to Clef’s list improves coverage enough to justify extra review.

Expand to independently judged full texts and multiple publishers before choosing a default. Count repeated screens once when estimating total effort.

## Preserve decisions

The [[experiments/exp-0013|isolated statement index]] passed replay and stale-save checks. The [[experiments/exp-0021|recovery test]] checked rollback, backup restore and competing edits. Preserve the existing desk until the index demonstrates an operational benefit and a reversible cutover is tested.

## Compose by subject

Both [[experiments/exp-0023|reviewed outlines]] were kept. One heading per statement prevented consolidation. Compare compatible outcome groups across fresh multi-paper subjects. Measure repetition, contradictions, omissions and time per accepted contribution.

## Evaluate model value

Complete independent passage judgments before promoting semantic retrieval. Remove one optional model at a time on identical inputs. Include loading and contention costs. Inspect [[decisions/adr-0011|scheduling assumptions]] before overlapping work.
