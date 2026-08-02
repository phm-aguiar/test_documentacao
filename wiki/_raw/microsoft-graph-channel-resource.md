---
resumo: "O Microsoft Graph Channel Resource permite a criação, gerenciamento e configuração de canais em equipes do Microsoft Teams, suportando diferentes tipos de membros e funcionalidades avançadas como migração e provisionamento de email."
---

# Microsoft Graph — Channel Resource

## Overview

A **channel** is a collection of conversations and messaging endpoints that belongs to a Microsoft Teams team. Channels support three membership types (`standard`, `private`, and `shared`) and can be configured with a `layoutType` (e.g., `post`, `chat`). They also support migration mode for importing historical messages, and optional email provisioning for external communication.

## membershipType Values

| Value | Description |
| --- | --- |
| `standard` | Visible to all members of the team. |
| `private` | Restricted to specific members; not team-visible. |
| `shared` | Shared across teams/tenants; supports `incomingChannels`. |

## Permissions Summary

| Operation | Lowest Privilege (Delegated) | Lowest Privilege (Application) |
| --- | --- | --- |
| Create channel | `Channel.Create` | `Channel.Create.Group` |
| List / Get channels | `Channel.ReadBasic.All` | `ChannelSettings.Read.Group` or `Channel.ReadBasic.All` |
| Update channel | `Channel.ReadWrite` | — |
| Delete channel | `Channel.Delete.All` | `Channel.Delete.Group` |
| Archive / Unarchive | `ChannelSettings.ReadWrite.All` | `ChannelSettings.ReadWrite.All` |
| startMigration / completeMigration | — (not supported delegated) | `Teamwork.Migrate.All` |
| doesUserHaveAccess | `ChannelMember.Read.All` | `ChannelMember.Read.All` |
| provisionEmail / removeEmail | `ChannelSettings.ReadWrite.All` | — |
| filesFolder | `Files.Read.All` | `Files.Read.All` |
| getAllMessages | — (not supported delegated) | `ChannelMessage.Read.All` |
| getAllRetainedMessages | — (not supported delegated) | `ChannelMessage.Read.All` |

## Related Pages

- Chat
- chatMessage
- Member
- Apps-Tabs