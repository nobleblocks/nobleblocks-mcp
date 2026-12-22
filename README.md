# NobleBlocks MCP server

<!-- mcp-name: com.nobleblocks/nobleblocks-mcp -->

Search research papers and clinical trials on [NobleBlocks](https://www.nobleblocks.com) from Claude, ChatGPT, Cursor, VS Code and other AI assistants. Your assistant can look up a paper, follow its citations and give you a reference to paste.

There is nothing to install. You need a NobleBlocks account.

## Connect

Server address:

```
https://mcp.nobleblocks.com/mcp
```

1. Add this address to your assistant as a custom connector (a remote MCP server).
2. Your browser opens NobleBlocks. Sign in, or create an account.
3. Choose **Allow**. You go back to your assistant.

**Claude:** Settings → Connectors → Add custom connector.

**Claude Code:** run this, then type `/mcp`, choose nobleblocks and sign in.

```bash
claude mcp add --transport http nobleblocks https://mcp.nobleblocks.com/mcp
```

**Cursor:** add this to `~/.cursor/mcp.json`.

```json
{
  "mcpServers": {
    "nobleblocks": { "url": "https://mcp.nobleblocks.com/mcp" }
  }
}
```

The [documentation](https://www.nobleblocks.com/docs/mcp) has the steps for ChatGPT, Codex, VS Code and Windsurf. It also explains how to use an API key if your assistant can't open a sign-in page.

## What it can do

All 12 tools only read. They never change anything in your account.

| Tool | What it does |
|---|---|
| `search_papers` | Finds papers and preprints by topic, with filters for year and citations |
| `search_trials` | Finds clinical trials registered at ClinicalTrials.gov |
| `get_paper` | Gives the details of one paper: authors, journal, abstract, identifiers, retraction status |
| `get_citing_papers` | Lists the papers that cite a paper |
| `get_references` | Lists the papers a paper cites |
| `find_similar` | Finds papers on the same topic as a paper |
| `search_authors` | Finds researchers by name |
| `get_author` | Shows a researcher's profile and linked papers |
| `get_citation` | Writes one reference in BibTeX, RIS or APA 7 |
| `cite_papers` | Writes a reference list for up to 50 papers |
| `search`, `fetch` | The same search and lookup, in the form some assistants expect |

## Try it

- "Find recent papers on mRNA vaccine stability published after 2022."
- "Get the details of DOI 10.1038/s41586-020-2649-2."
- "Which papers cite it most? Give me the top five in BibTeX."

Check a paper itself before you rely on it. An assistant can misread an abstract.

## Your account

See or disconnect your assistants in Settings → Connected apps on NobleBlocks. The [privacy policy](https://www.nobleblocks.com/privacy) says what we keep when you use the connector.

Fair-use limits apply. Bulk download is not offered.

## The old local version

The version that ran on your own computer is no longer maintained; its code is in the [v2.0.0 release](https://github.com/nobleblocks/nobleblocks-mcp/releases/tag/v2.0.0).

## Help

Write to [info@nobleblocks.com](mailto:info@nobleblocks.com) or [open an issue](https://github.com/nobleblocks/nobleblocks-mcp/issues). Never put an API key in an issue.

## License

MIT. See [LICENSE](LICENSE).
