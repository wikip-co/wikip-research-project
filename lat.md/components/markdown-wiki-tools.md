# markdown-wiki-tools

Index wiki articles and references to identify possible destinations and duplicate citations.

## Operating rule

The index follows the content checkout. Refresh it after page changes. A similar name may refer to a derivative or a formulation with different ingredients.

Start at [[markdown-wiki-tools/src/markdown_wiki_tools/index.py#load_articles]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/markdown-wiki-tools/tree/9cfdf4472b31992cc099703e87fb02f1aa348267/docs/diagrams) for the local flow.

## Verification

Compare a cached lookup with a fresh parse and inspect the matching reference. Keep ambiguous names for an editor.

Follow [[markdown-wiki-tools/tests/test_wiki_tools.py]] for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[markdown-wiki-tools-operation|Resolve a subject and citation]]
- [[markdown-wiki-tools-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 9cfdf4472b](https://github.com/wikip-co/markdown-wiki-tools/blob/9cfdf4472b31992cc099703e87fb02f1aa348267/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
