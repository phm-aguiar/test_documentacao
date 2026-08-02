---
resumo: "O recurso `chat` do Microsoft Graph representa conversas entre um ou mais participantes, categorizadas em tipos como 1:1, grupo e reunião. Este recurso é central para o modelo de mensagens Teams e está ligado a mensagens de chat, membros e aplicativos/tabs."
---

## Overview

The `chat` resource in Microsoft Graph represents a conversation (chat) between one or more participants — users or applications. Chats are categorized into three types: **oneOnOne** (1:1 between two users), **group** (multi-user with a topic), and **meeting** (tied to an online meeting instance). This resource is central to the Teams messaging model and connects with chat messages, references/[[ms-graph-member-resource|members]], and references/[[ms-graph-apps-tabs-resource|apps/tabs]].

## chatType Values

| Member | Description |
|--------|-------------|
| `oneOnOne` | A 1:1 chat. Member list size is fixed; members cannot be removed or added. |
| `group` | A group chat. Member list (minimum two people) can be updated later. |
| `meeting` | Chat associated with an online meeting; created as part of meeting creation. |
| `unknownFutureValue` | Evolvable enumeration sentinel. Do not use. |

## Permissions Summary

| Operation | Least-Privileged Delegated Permission |
|-----------|---------------------------------------|
| Create chat | `Chat.Create` |
| List chats | `Chat.ReadBasic` |
| Get chat | `Chat.ReadBasic` |
| Update chat | `Chat.ReadWrite` |
| Delete chat | `Chat.ManageDeletion.All` |
| removeAllAccessForUser | `Chat.ReadWrite.All` |
| Get user-app chat | `TeamsAppInstallation.ReadForUser` |
| List members | `Chat.ReadBasic` |
| List messages | `Chat.Read` |
| List installed apps | `Chat.Read` |

## Related Pages

- chatMessage Resource
- references/[[ms-graph-channel-resource|Channel Resource]]
- references/[[ms-graph-member-resource|Conversation Members]]
- references/[[ms-graph-apps-tabs-resource|Apps, Tabs & Pinned Messages]]