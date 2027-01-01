# Build from the intended content revision

[[wikip.co/scripts/prepare-content]] checks an explicit CONTENT_REPO_ROOT, then a sibling checkout, then the managed checkout.

Verify the selected path and revision. An existing checkout can contain working changes. Inspect both tracked and untracked inputs before a release.

The preparation step mirrors files into the generated posts directory with exclusions and deletion. It rejects a nested Git checkout at the destination. Keep editable sources outside that output directory. Inspect [[wikip.co/site-content-excludes.txt]] before diagnosing a missing page.

## Troubleshooting and verification

Preparation restores timestamps for unchanged tracked pages and preserves working changes for cache invalidation.

Follow [[wikip.co/scripts/build-site]] from preparation to rendering. Compare a changed page against a fresh build if the output appears stale.

A merge in content can trigger downstream work. Inspect the actual build result and the public page including its citation links. A successful repository event alone cannot establish what readers received.

See [[wikip-co-diagrams|the system views]] and [[wikip-co|the component overview]].

[[wikip.co/tests/test_prepare_content.py#Preparation]] exercises the timestamp rules using a disposable checkout.

[Source at 805b1ece95](https://github.com/wikip-co/wikip.co/blob/805b1ece9585545cbf83b71d0aa787b4df8ee6ee/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
