# research-dashboard

Present jobs, draft cards and independent statement samples. A saved keep updates private editorial state.

## Operating rule

Check the source digest and latest edit version before appending. Export only current keeps. Count all measured intervals including repeated saves and skips.

Start at [[research-dashboard/extracts.py#save]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/research-dashboard/tree/208b3695b3d35d7028183e181395e904e1cb31a9/docs/diagrams) for the local flow.

## Verification

Inspect the original wording, quotation and surrounding context. Compare evidence JSON with the grouped outline. The running application has no user authentication and belongs on a trusted network.

Follow [[research-dashboard/tests/test_app.py]] for the corresponding check or workflow.

## Private samples

[[research-dashboard/samples.py#register]] stores verified samples apart from article cards. [[research-dashboard/extracts.py#abbreviation_context]] shows source wording when a proposed expansion looks unfamiliar.

[[research-dashboard/daily.py#enqueue]] checks capacity before queuing an optional daily sample. Enabling scheduling is an operator decision.

## Explore

Trace one operation across the commands and the component diagrams.

- [[research-dashboard-operation|Start a private review desk]]
- [[research-dashboard-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 208b3695b3](https://github.com/wikip-co/research-dashboard/blob/208b3695b3d35d7028183e181395e904e1cb31a9/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
