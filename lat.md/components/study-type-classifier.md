# study-type-classifier

Distinguish study design from the population or biological setting of a result.

## Operating rule

Use the design and scope together. A review can describe prior laboratory findings without directly testing them. Preserve uncertainty when evidence conflicts.

Start at [src/study_type_classifier/classifier.py#classify_study_type](https://github.com/wikip-co/study-type-classifier/blob/168fc092e2aad2290f6628030c9d1ab4c6126ba8/src/study_type_classifier/classifier.py#L410). See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/study-type-classifier/tree/168fc092e2aad2290f6628030c9d1ab4c6126ba8/docs/diagrams) for the local flow.

## Verification

Compare the title, abstract and publication type signals. Check whether a change turns a methods description into a finding.

Follow [tests/test_classifier.py](https://github.com/wikip-co/study-type-classifier/blob/168fc092e2aad2290f6628030c9d1ab4c6126ba8/tests/test_classifier.py) for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[study-type-classifier-operation|Distinguish design from scope]]
- [[study-type-classifier-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 168fc092e2](https://github.com/wikip-co/study-type-classifier/blob/168fc092e2aad2290f6628030c9d1ab4c6126ba8/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
