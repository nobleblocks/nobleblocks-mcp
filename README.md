# NobleBlocks for Claude

<!-- mcp-name: com.nobleblocks/nobleblocks-mcp -->

Use the NobleBlocks paper database and your own NobleBlocks literature reviews from Claude.
Claude does the reading and writing on your own Claude plan; NobleBlocks answers the data requests.

The connector is hosted. There is nothing to install:

```
https://mcp.nobleblocks.com/mcp
```

## Add it to Claude

**Claude (web, desktop and mobile).** Open Settings › Connectors, choose *Add custom connector*, paste the URL above and
press *Add*. The first time Claude uses a NobleBlocks tool it asks you to connect: sign in with your NobleID and press
*Allow*.

**Claude Code.**

```bash
claude mcp add --transport http nobleblocks https://mcp.nobleblocks.com/mcp
```

Then run `/mcp` in Claude Code and sign in.

A NobleBlocks account is needed. If you made an API key in NobleBlocks Settings › API keys, you can send it as
`Authorization: Bearer <key>` instead of signing in; a key gives the paper tools only.

## Tools

Papers (read only):

| Tool | What it does |
|------|--------------|
| `search_papers` | Search papers by topic, title words or author, with year, citation, source and language filters |
| `search_trials` | Search clinical trial registrations |
| `get_paper` | One record by DOI, NobleID, PubMed id, arXiv id, OpenAlex id or trial id |
| `get_references`, `get_citing_papers` | The papers a paper cites, and the papers that cite it |
| `find_similar` | Papers on the same topic as a paper; the answer says how they were found |
| `search_authors`, `get_author` | Researchers by name or ORCID iD |
| `get_citation`, `cite` | BibTeX, RIS or APA references |
| `search`, `fetch` | The same records in the shape some assistants expect |

Every record carries its permanent identifiers (DOI and NobleID when it has them) and a link to free full text when
one is known.

Your literature reviews (after you sign in):

| Tool | What it does |
|------|--------------|
| `list_my_reviews`, `get_review` | Your literature reviews: question, criteria, extraction columns and PRISMA counts |
| `list_review_papers` | The records in a literature review |
| `create_review` | Start a private draft literature review |
| `add_papers_to_review` | Add papers from the NobleBlocks database |
| `suggest_screening`, `suggest_extraction` | Record screening and extraction **suggestions** |

Suggestions from Claude are saved as "AI · run by Claude (your name)". Nothing counts until you or your team confirm
it on NobleBlocks. Claude cannot make a final screening decision, publish, share or delete anything, and every step is
kept in the literature review's history on NobleBlocks.

## Fair use

Results per request and use per account are limited, and bulk download is not offered.

## This repository

The Python package in this repository (`nobleblocks_mcp`) is an earlier local client. It is no longer maintained and
is not published; use the hosted connector above.

## License

MIT. See [LICENSE](LICENSE).
