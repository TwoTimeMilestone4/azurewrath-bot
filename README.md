<img src="img/1.png" alt="Azurewrath bot avatar" width="70">

# Azurewrath Discord Bot

An open-source Discord.js bot fork with Azurewrath-themed branding and the
moderation, message-log, and utility features of
[`open-sourced-discord-bot`](https://github.com/AzureTime-Developer-s/open-sourced-discord-bot).

## Features

- `/ping` reports interaction latency, gateway latency, uptime, and system details.
- `/print` echoes text supplied by the user.
- `/message-logs` provides a private, paginated view of recent server messages.
- `/ban`, `/unban`, `/kick`, `/timeout`, `/mute`, `/unmute`, and `/purge`
  provide server moderation with Discord permission and role-hierarchy checks.
- Network bans can restrict a user across servers that use the same bot.
- Message activity is stored locally in SQLite and can include message edits,
  deletions, attachments, and author information.

Network bans and `/message-logs` require server Administrator permission.
Message logging is persistent and has no automatic retention policy. Protect
access to the local database and review applicable privacy requirements.

## Quick start

Requires Node.js 22 or newer with npm, or [Bun](https://bun.com/).

1. Copy `.env.example` to `.env`.
2. Set `DISCORD_TOKEN` and `DISCORD_CLIENT_ID`.
3. Optionally set `DISCORD_GUILD_ID` while developing to register commands only
   for a test server.
4. Install dependencies:

   ```sh
   npm install
   ```

5. Register the slash commands, then start the bot:

   ```sh
   npm run deploy-commands
   npm start
   ```

   With Bun, use `bun run deploy-commands:bun` and `bun run start:bun`.

Guild commands appear quickly after deployment. Global commands can take up to
an hour to propagate.

See [GETTING_STARTED.md](./GETTING_STARTED.md) for platform setup, Discord
application configuration, permissions, and troubleshooting.

## Available commands

| Command | Description |
|---|---|
| `/ping` | Display latency and host details. |
| `/print <text>` | Reply with the supplied text. |
| `/message-logs` | Browse this server's recent message logs. Administrator only. |
| `/ban <user> <scope> [duration_seconds] [reason]` | Ban a user from this server or across the bot network. |
| `/unban <user> <scope> [reason]` | Unban a user from this server or across the bot network. |
| `/kick <user> [reason]` | Kick a member from this server. |
| `/timeout <user> <duration_seconds> [reason]` | Time out a member for up to 28 days. |
| `/mute <user> [duration_seconds] [reason]` | Start a message mute. |
| `/unmute <user> [reason]` | End a message mute. |
| `/purge <amount> [reason]` | Delete 1-100 recent messages from the current channel. |

Discord command permissions are only the first authorization layer. The bot
also checks command-handler permissions and role hierarchy before moderation
actions.

## Local data

Runtime data is stored under `data/`. The main database is
`data/message-logs.sqlite`; it is ignored by Git and must not be committed.
Do not share a database dump or message log containing private server activity.

## Azurewrath lore

This fork uses an Azurewrath/Aspen theme for the bot experience. The in-repo
bot currently does not register separate Azurewrath quote or ability commands.
Character lore remains visual or descriptive context only.

- **Name:** Aspen
- **Azurewrath title:** The Sinbearer of Wrath
- **FORSAKEN status:** 8th killer
- **Health:** 1500
- **Movement:** 9.25 walk / 27.25 run
- **Voice:** LumiNovaVA
- **Reference:** [forsaken.wiki/Azure](https://forsaken.wiki/Azure)

Aspen was the botanist of the Family Home for The Reborn. After Two Time
stabbed him in the forest, Phosphorus turned his corpse into Azurewrath.

## Repository layout

```text
.env.example             Example Discord environment variables
.gitignore               Local environment and runtime-data exclusions
AGENTS.md                Repository-specific guidance for AI coding agents
CONTRIBUTING.md          Development and contribution guidance
GETTING_STARTED.md       Detailed platform and Discord setup guide
LICENSE                  MIT license
Patches-for-Azurewrath/  Source patch artifacts for Azurewrath features
README.md                Project overview and repository layout
img/                     Repository images
  1.png                  Bot avatar used at the top of this README
bun.lock                 Bun dependency lockfile
package.json             npm/Bun scripts and dependencies
src/
  commands/
    message-logs.js      Private paginated message-log command
    message-logs.test.js Message-log tests
    moderation.js        Moderation command definitions and handlers
    moderation.test.js   Moderation tests
    ping.js              Ping command
    print.js             Print command
  config.js              Required environment-variable validation
  deploy-commands.js     Slash-command serialization and registration
  index.js               Discord client startup and event/command wiring
  message-log-store.js   SQLite schema and message-log reads/writes
  moderation-lifecycle.js
                         Mute expiry and network-ban reconciliation
data/                    Created at runtime; ignored by Git
```

## Development

Run tests with:

```sh
npm test
```

Or with Bun:

```sh
bun test
```

Tests use local mocks and do not contact Discord or perform moderation actions.
For setup details and contribution guidance, see
[GETTING_STARTED.md](./GETTING_STARTED.md),
[CONTRIBUTING.md](./CONTRIBUTING.md), and [AGENTS.md](./AGENTS.md).

## License

This project is published under the MIT License. See [LICENSE](./LICENSE).
