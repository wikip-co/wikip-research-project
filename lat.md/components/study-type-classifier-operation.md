# Distinguish design from scope

The classify command in [src/study_type_classifier/cli.py](https://github.com/wikip-co/study-type-classifier/blob/168fc092e2aad2290f6628030c9d1ab4c6126ba8/src/study_type_classifier/cli.py) accepts a title, abstract and additional evidence such as body text.

Use the same inputs on both sides of a regression test. Inspect the label and subject scope independently. A review can discuss humans, animals and cell lines without enrolling any participants.

Read [src/study_type_classifier/classifier.py#classify_study_type](https://github.com/wikip-co/study-type-classifier/blob/168fc092e2aad2290f6628030c9d1ab4c6126ba8/src/study_type_classifier/classifier.py#L410) for how competing cues are resolved. References to prior trials or a call for future research can contain stronger keywords than the paper's own design.

## Troubleshooting and verification

Reduce a disputed label to a short fixture.

Compare a sentence describing enrollment with the same terms cited as previous research. Then vary singular and plural population terms using [tests/test_plural_scope.py](https://github.com/wikip-co/study-type-classifier/blob/168fc092e2aad2290f6628030c9d1ab4c6126ba8/tests/test_plural_scope.py).

Pass the resulting design and population to the controller with the source. A classifier label cannot establish who received an intervention or whether it worked. Preserve explicit uncertainty where the text mixes several kinds of evidence.

See [[study-type-classifier-diagrams|the system views]] and [[study-type-classifier|the component overview]].

[Source at 168fc092e2](https://github.com/wikip-co/study-type-classifier/blob/168fc092e2aad2290f6628030c9d1ab4c6126ba8/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
