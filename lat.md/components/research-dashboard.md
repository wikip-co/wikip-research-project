# research-dashboard

Present jobs, draft cards and independent statement samples. A saved keep updates private editorial state.

## Operating rule

Check the source digest and latest edit version before appending. Export only current keeps. Count all measured intervals including repeated saves and skips.

Start at [extracts.py#save](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/extracts.py#L141). See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/research-dashboard/tree/82f2e1df83a14947bba469a742ed65bf02bb25f0/docs/diagrams) for the local flow.

## Verification

Inspect the original wording, quotation and surrounding context. Compare evidence JSON with the grouped outline. The running application has no user authentication and belongs on a trusted network.

Follow [tests/test_app.py](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/tests/test_app.py) for the corresponding check or workflow.

## Private samples

[samples.py#register](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/samples.py#L49) stores verified samples apart from article cards. [extracts.py#abbreviation_context](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/extracts.py#L55) shows source wording when a proposed expansion looks unfamiliar.

[daily.py#enqueue](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/daily.py#L12) checks capacity before queuing an optional daily sample. Enabling scheduling is an operator decision.

## Explore

Trace one operation across the commands and the component diagrams.

- [[research-dashboard-operation|Start a private review desk]]
- [[research-dashboard-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 82f2e1df83](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
