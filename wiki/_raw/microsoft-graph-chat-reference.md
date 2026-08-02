---
resumo: "O Microsoft Graph Chat & Channel API Reference Hub fornece referências consolidadas para operações de chat e canais do Teams, incluindo criação, leitura, atualização e exclusão de chats e canais. O foco está nos recursos chatMessage, conversationMember e Apps/Tabs."
---

# Microsoft Graph — Chat & Channel API Reference Hub

## Purpose

This hub indexes the consolidated Microsoft Graph API reference pages for Teams chat and channel operations. Source: 66 raw documentation pages from `wiki-claude/_raw/` (MS Graph v1.0 PT-BR) distilled into 5 resource pages.

**Scope:** Chat, Channel, chatMessage, conversationMember, and Apps/Tabs resources.  
**Excluded:** Team-level operations, calendar, calls, meetings (outside chat scope).  
**Relevance to 42 Chat:** Feature 103 (Messaging Expansion) uses chat/message/member patterns aligned with these MS Graph APIs.

## Quick Endpoint Reference

### Chat Operations
| Operation | Endpoint | Key Permissions |
|-----------|----------|-----------------|
| Create chat | `POST /chats` | `Chat.Create` |
| List chats | `GET /chats`, `GET /me/chats` | `Chat.ReadBasic` |
| Get chat | `GET /chats/{id}` | `Chat.ReadBasic` |
| Update chat (topic) | `PATCH /chats/{id}` | `Chat.ReadWrite` |
| Delete chat | `DELETE /chats/{id}` | `Chat.ManageDeletion.All` |
| Remove user access | `POST /chats/{id}/removeAllAccessForUser` | `Chat.ReadWrite.All` |

### Channel Operations
| Operation | Endpoint | Key Permissions |
|-----------|----------|-----------------|
| Create channel | `POST /teams/{team-id}/channels` | `Channel.Create` |
| List channels | `GET /teams/{team-id}/channels` | `Channel.ReadBasic.All` |
| Get channel | `GET /teams/{team-id}/channels/{id}` | `Channel.ReadBasic.All` |
| Update channel | `PATCH /teams/{team-id}/channels/{id}` | `Channel.ReadWrite.All` |
| Delete channel | `DELETE /teams/{team-id}/channels/{id}` | `Channel.ReadWrite.All` |
| Archive/Unarchive | `POST /.../channels/{id}/archive` | `Channel.ReadWrite.All` |

### Message Operations
| Operation | Endpoint | Key Permissions |
|-----------|----------|-----------------|
| Send channel message | `POST /teams/{id}/channels/{id}/messages` | `ChannelMessage.Send` |
| List channel messages | `GET /teams/{id}/channels/{id}/messages` | `ChannelMessage.Read.All` |
| Send chat message | `POST /chats/{id}/messages` | `Chat.ReadWrite` |
| List chat messages | `GET /chats/{id}/messages` | `Chat.Read` |
| Soft delete | `DELETE /.../messages/{id}` | `Chat.ReadWrite` / `ChannelMessage.Send` |
| Delta (all user messages) | `GET /chats/getAllMessages?delta` | `Chat.Read.All` (app-only) |

### Member Operations
| Operation | Endpoint | Key Permissions |
|-----------|----------|-----------------|
| Add chat member | `POST /chats/{id}/members` | `Chat.ReadWrite` |
| List chat members | `GET /chats/{id}/members` | `Chat.ReadBasic` |
| Add channel member | `POST /teams/{id}/channels/{id}/members` | `ChannelMember.ReadWrite.All` |
| List channel members | `GET /teams/{id}/channels/{id}/members` | `ChannelMember.Read.All` |

## Source Traceability

All 5 resource pages derived from `wiki-claude/_raw/` (66 files, MS Graph v1.0 PT-BR, ingested 2026-06-30).  
Raw files retained in `_raw/` per consolidation policy.