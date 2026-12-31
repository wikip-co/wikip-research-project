# Build from the intended content revision

[scripts/prepare-content](https://github.com/wikip-co/wikip.co/blob/7e10d9491a9f47097c8bc42ed57cbb05c6d71d8a/scripts/prepare-content) checks an explicit CONTENT_REPO_ROOT, then a sibling checkout, then the managed checkout.

Verify the selected path and revision. An existing checkout can contain working changes. Inspect both tracked and untracked inputs before a release.

The preparation step mirrors files into the generated posts directory with exclusions and deletion. It rejects a nested Git checkout at the destination. Keep editable sources outside that output directory. Inspect [site-content-excludes.txt](https://github.com/wikip-co/wikip.co/blob/7e10d9491a9f47097c8bc42ed57cbb05c6d71d8a/site-content-excludes.txt) before diagnosing a missing page.

## Troubleshooting and verification

Preparation restores timestamps for unchanged tracked pages and preserves working changes for cache invalidation.

Follow [scripts/build-site](https://github.com/wikip-co/wikip.co/blob/7e10d9491a9f47097c8bc42ed57cbb05c6d71d8a/scripts/build-site) from preparation to rendering. Compare a changed page against a fresh build if the output appears stale.

A merge in content can trigger downstream work. Inspect the actual build result and the public page including its citation links. A successful repository event alone cannot establish what readers received.

See [[wikip-co-diagrams|the system views]] and [[wikip-co|the component overview]].

[Source at 7e10d9491a](https://github.com/wikip-co/wikip.co/blob/7e10d9491a9f47097c8bc42ed57cbb05c6d71d8a/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
