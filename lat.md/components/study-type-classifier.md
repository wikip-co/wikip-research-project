# study-type-classifier

Distinguish study design from the population or biological setting of a result.

## Operating rule

Use the design and scope together. A review can describe prior laboratory findings without directly testing them. Preserve uncertainty when evidence conflicts.

Start at [[study-type-classifier/src/study_type_classifier/classifier.py#classify_study_type]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/study-type-classifier/tree/2aeb15010fd395552261303e42a0d6f452577b48/docs/diagrams) for the local flow.

## Verification

Compare the title, abstract and publication type signals. Check whether a change turns a methods description into a finding.

Follow [[study-type-classifier/tests/test_classifier.py]] for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[study-type-classifier-operation|Distinguish design from scope]]
- [[study-type-classifier-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 2aeb15010f](https://github.com/wikip-co/study-type-classifier/blob/2aeb15010fd395552261303e42a0d6f452577b48/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
