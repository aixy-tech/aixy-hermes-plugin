# Aixy for Hermes

![Aixy for Hermes: a winged caduceus on a plinth carrying the Aixy wordmark](assets/cover.jpg)

**Run [Hermes Agent](https://github.com/NousResearch/hermes-agent) through [Aixy](https://aixy-gateway.com): guided inference setup, plus optional MCP tools.**

Setup points a Hermes profile at your Aixy gateway and lets you choose a model from its catalog.
Model requests carry Hermes' conversation ID, so Aixy Activity can group them by session. Aixy MCP
tools through browser OAuth are a separate, explicit choice.

[Install](#install) · [Optional MCP](#optional-mcp) ·
[Optional team memory](#optional-team-memory) · [What setup changes](#what-setup-changes) ·
[Aixy](https://aixy-gateway.com)

Requires Hermes 0.22.5+ and an interactive terminal.

## Install

1. Install and enable the plugin:

   ```bash
   hermes plugins install aixy-tech/aixy-hermes-plugin --enable
   ```

2. Run the guided setup:

   ```bash
   hermes aixy setup
   ```

3. Enter your gateway, project API key (hidden), and model. Hermes manages context automatically.
4. Confirm to make Aixy your default provider, then start a new Hermes session.

For routes Hermes cannot identify, `--context-length <tokens>` lets you set a known limit.

## Optional MCP

Setup offers to connect MCP through browser OAuth. The default is **No**. To connect it later:

```bash
hermes aixy mcp
```

Choose your tools, then start a new Hermes session.

## Optional team memory

[Aixy team memory](https://docs.aixy-gateway.com/agent-tools/team-memory) keeps facts your agents
learn, such as corrections and decisions. After you connect MCP, setup offers to use it in Hermes.
The default is **No**. To turn it on later, or off again:

```bash
hermes aixy memory
hermes aixy memory --off
```

It needs the `aixy_memory` tool in your MCP selection and team memory turned on in your Aixy
organization. Hermes' own memory keeps working as before.

## What setup changes

- **Profile.** Setup reads and updates the selected Hermes profile.
- **Network.** It fetches your gateway's model catalog using the project key. It sends no
  inference requests.
- **Credentials.** The project key is stored through Hermes.
- **Requests.** Model requests carry Hermes' conversation ID in `X-Aixy-Session-ID` so Activity can
  group them.
- **MCP, only if you opt in.** Setup launches Hermes' native CLI with the selected profile and
  process environment, with unattended and YOLO flags disabled. It contacts your MCP endpoint and
  OAuth service and saves the connection settings and credentials through Hermes. Normal tool
  approvals remain in place.
- **Team memory, only if you opt in.** A `pre_llm_call` hook adds a short reminder to your message
  once per session, and again if compaction removed it. It asks the model to search team memory and
  propose facts. Hermes' automatic memory review may also call `aixy_memory`, so it can send facts
  from a conversation to your Aixy organization without asking you first. Aixy screens each
  proposal before it is saved. The hook looks in the session only for its own reminder and sends
  nothing itself. Until you opt in, it does nothing.
- **Nothing else.** The plugin adds the `hermes aixy` commands and that hook: no runtime tools, no
  separate telemetry or background services. Loading it never reads credentials, changes
  configuration, or connects to a service.

## More

[Native contract checks](tests/native/README.md) · [MIT license](LICENSE)
