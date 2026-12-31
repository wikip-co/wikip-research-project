# markdown-wiki-tools

Index wiki articles and references to identify possible destinations and duplicate citations.

## Operating rule

The index follows the content checkout. Refresh it after page changes. A similar name may refer to a derivative or a formulation with different ingredients.

Start at [src/markdown_wiki_tools/index.py#load_articles](https://github.com/wikip-co/markdown-wiki-tools/blob/5ab0be5e9971a36dad2b4f80bc24dae5a52bc398/src/markdown_wiki_tools/index.py#L73). See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/markdown-wiki-tools/tree/5ab0be5e9971a36dad2b4f80bc24dae5a52bc398/docs/diagrams) for the local flow.

## Verification

Compare a cached lookup with a fresh parse and inspect the matching reference. Keep ambiguous names for an editor.

Follow [tests/test_wiki_tools.py](https://github.com/wikip-co/markdown-wiki-tools/blob/5ab0be5e9971a36dad2b4f80bc24dae5a52bc398/tests/test_wiki_tools.py) for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[markdown-wiki-tools-operation|Resolve a subject and citation]]
- [[markdown-wiki-tools-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 5ab0be5e99](https://github.com/wikip-co/markdown-wiki-tools/blob/5ab0be5e9971a36dad2b4f80bc24dae5a52bc398/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
