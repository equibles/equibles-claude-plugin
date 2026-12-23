# OpenAI listing

- `.codex-plugin/plugin.json` updates the existing Equibles listing in OpenAI's plugin portal; it is not a new connection installer.
- Keep the package `name` stable. Each release sets one new `version` in both packages; the release steps are on the [`evals` branch](https://github.com/equibles/equibles-claude-plugin/tree/evals#release).
- The portal holds the OAuth authorization; the package declares the server through `"mcpServers": "./.mcp.json"`, or the upload fails with "Keep the existing MCP connection".
- `.mcp.json` takes no `$schema` key; the validator rejects extra inputs.
- A version in review blocks every upload; cancelling its review needs the owner's approval (the published version stays live).
- `interface.shortDescription` must fit 30 characters; keep both "stock" and "stocks" across the subtitle and description.
- Keep reviewer credentials outside the package; omitted review information and country targeting keep the portal's values.
- Follow [OpenAI's update process](https://developers.openai.com/plugins/deploy/submission#update-your-published-plugin): upload to the existing listing, resolve the required checks, submit for review, and publish after approval. An upload alone does not change the public listing.

Build the upload from the repository root, keeping the hidden manifest directory:

```sh
zip -r /tmp/equibles-openai-<version>.zip .codex-plugin .mcp.json assets skills
unzip -t /tmp/equibles-openai-<version>.zip
```
