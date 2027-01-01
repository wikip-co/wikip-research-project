# Resolve a subject and citation

[[markdown-wiki-tools/src/markdown_wiki_tools/index.py#load_articles]] reads the Markdown collection and can reuse cached records.

[[markdown-wiki-tools/src/markdown_wiki_tools/frontmatter.py]] handles page metadata. Check the chosen repository and domain before comparing hits across runs.

Use [[markdown-wiki-tools/src/markdown_wiki_tools/search.py]] to investigate candidate destinations. Reference identity is a separate question. [[markdown-wiki-tools/src/markdown_wiki_tools/refs.py#check_reference]] uses normalized identifiers and links. A synonym can suggest a page even when the citation is absent.

## Troubleshooting and verification

Compare a fresh parse with an indexed search after changing a heading, alias or footnote.

Use the existing citation to inspect the outcome already covered. A paper can support more than one distinct statement.

Inspect [[markdown-wiki-tools/src/markdown_wiki_tools/lint.py]] for formatting failures and [[markdown-wiki-tools/src/markdown_wiki_tools/tags.py]] for inconsistent vocabulary. Resolve ambiguous destinations before handing a path to the publisher. Recheck the final diff against the same content revision.

See [[markdown-wiki-tools-diagrams|the system views]] and [[markdown-wiki-tools|the component overview]].

[Source at f467d87338](https://github.com/wikip-co/markdown-wiki-tools/blob/f467d87338e98f5099e867d81db90c71ae81432b/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
