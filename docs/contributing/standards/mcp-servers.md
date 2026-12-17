# MCP server standards

These rules cover a project that lets a person connect their own AI assistant to their account
through an MCP server. They sit on top of the MCP specification and never repeat it. Section 12
says how exceptions are made. The sections above **Project additions** are shared unchanged with
our other repositories, so edit this repository's rules in that last section only.

Every rule here comes from testing a real server with a real client. When a test finds a
problem that a rule would have prevented, the rule is added here.

## 1. What the server is built on

- **django-mcpz serves the protocol and OAuth.** Discovery, client registration, PKCE, token
  rotation, origin checks and JSON-RPC errors are its work. Never reimplement them, and never
  wrap the package in one of our own. What the package does not do yet, the server goes without
  until the package does it.
- **Tools only, for now.** django-mcpz serves tools, not prompts or resources. Nothing is built
  by hand to serve them. When the package serves them, section 9 says what moves.
- **The account side comes from django-mvp-accounts.** The consent page, the list of
  connections, disconnecting and the Account Center entry are shared. A project supplies its own
  wording, never its own copy of those pages.
- **No new models for the connection.** Which assistants are connected, and whether each may
  change records, live in django-mcpz's own tables (section 5).

## 2. Tools

| Every tool has | Because |
|---|---|
| A `title` | Clients show it to the person. Without one they show the bare name. |
| `read_only=True`, or `destructive=False` when it only adds or changes | Without them the specification treats every tool as destructive, and clients warn on every call. |
| `destructive=True` only when it removes or overwrites something the person made | The warning then means something. |
| `open_world=False`, unless it reaches outside the site | Without it clients assume the tool reaches the open internet. |
| `idempotent=True` when calling it twice changes nothing more | The client can then retry it safely. |
| A return type that is a `msgspec.Struct`, never `dict` | django-mcpz builds the `outputSchema` from it, so the assistant knows the result's shape before calling. |
| A description that says what it returns, and which tool gives the ids it takes | The assistant picks tools from their descriptions alone. |

- **Parameters are a `msgspec.Struct`** with a `Meta(description=…)` on every field. Its
  docstring and descriptions are written for the assistant, in plain text: no reStructuredText
  backticks, no class names, nothing a reader outside the code cannot use.
- **Every list has `max_length` and every free-text field has `max_length`.** A limit stated
  only in prose is no limit.
- **Leaving a field out means "leave it unchanged".** Clearing it takes an explicit value that
  the field's description names: `""` for text, `[]` for a list, `"none"` for a choice or a link
  to another record. Every field that can be set can be cleared. Never `0` or `""` as a stand-in
  for "not given".
- **A field that must not be empty refuses empty input.** A note that explains something is
  required whenever the call carries one.
- **Two parameters that cannot be used together are refused together**, never one silently
  ignored.

## 3. Ids and errors

- **Every id comes from a named tool.** An unknown id is refused with a message naming the tool
  that lists that kind of record: "There is no step with that id. `get_ladder` gives a ladder's
  step ids."
- **An unknown id, an id of the wrong kind and someone else's id get the same message.** Nothing
  in the reply shows that a record exists.
- **A list with one bad id names that id**, and nothing in the call is written.
- **Anything the assistant can act on is a `ToolError`**, returned as a tool result with
  `isError`. A protocol error is only for a request that is malformed.
- **Writes are atomic.** A refused call leaves nothing behind.
- **A call that changes nothing succeeds and says so** in a `note`, the same way in every tool.
  Adding something already present, removing something absent, clearing something already clear:
  all succeed with a note.
- **A change that leaves related data stale says so** in its result, and names the call that
  would bring it up to date.
- **A write returns what was stored**, so the assistant can see what the server kept.
- **Duplicates are refused the same way for every kind of record** that the person names, with
  case and surrounding spaces ignored, and the existing record's id in the message.
- **Messages are grammatical for every noun they are filled with** ("an obsession", "a step").

## 4. Write access

- **The shared packages support only what django-mcpz supports (Sam, 2026-12-08).** django-mcpz
  stores a token's scope and never checks it, so django-mvp-accounts offers no Read-only or Read
  and change choice, and nothing rewrites a scope on django-mcpz's rows. A project that needs the
  choice builds it itself: the consent page's `consent.access` block, and the connection row
  template's blocks for showing and changing it. No new models either way.
- **Where a project offers Read-only, it is preselected,** with one sentence under it saying
  what the assistant cannot do.
- **Changing tools stay listed when access is Read-only.** A call is refused with a `ToolError`
  that says where the person turns changing on. Never hide tools with django-mcpz's
  `permission` hook: an assistant connected before the change still offers them, and gets an
  error that looks like a broken server.
- **An assistant never deletes.** Where a record can be retired, the server offers archiving.
- **History the person built is not the assistant's to rewrite.** Once a record carries
  practice, answers or other history, the assistant cannot change what it means: its title, or
  what it belongs to. The person can, in the app. The refusal says so.
- **A project whose data is sensitive records every change an assistant makes** and lets the
  person undo it. That record is the project's own model, kept to that project. When the person
  undoes a change, the server tells the assistant so: a lookup of an undone record says it was
  undone, never just that it does not exist.

## 5. Connections

- **A connection is a client with a token that is live or can be refreshed.** It is never
  recorded when the person presses Allow. An approval whose code was never exchanged is no
  connection, and it disappears when the code expires.
- **Each connection shows the client's name, when it connected (date and time), the host it
  redirects to, and where its name comes from,** in one badge that explains itself when
  pressed: the publisher's host in green (a client ID metadata document), "Local agent"
  (returns to localhost), or the redirect host in amber with a warning sign (registered itself,
  returns elsewhere). Nobody verifies a client, so never call it "verified". Two connections
  with the same name can always be told apart.
- **Disconnecting revokes every token of that connection at once.**
- **The consent page shows the redirect host and the same name-source badge,** with a warning
  only for an unconfirmed name, so a look-alike cannot pass for the real app.

## 6. What the tools return

- **Dates and times are in the account's time zone**, with the offset. "Today" in one tool is
  "today" in every other.
- **A list says how many there are and whether it was cut off**: `total` and `truncated`.
- **A figure worked out from records carries the count it came from.** With fewer than three
  records, the records' values are returned instead of a summary, so the assistant never reads a
  pattern into one or two readings.
- **Everything the server promises the assistant exists in the data.** A field the instructions
  rely on, such as a name, is never empty without the instructions saying what to do instead.
- **Results are compact.** Nothing is repeated per item that the call states once. A list gives
  what is needed to choose a record, and the record's own tool gives the rest.
- **A record's state is the real state.** When the app shows that something has been practised,
  answered or used, the tool shows it too, with how often and when last.

## 7. Search

- **Matching ignores case and accents**: `a`, `ä` and `ae` find each other.
- **Every word must match, in any order, at the start of a word.** Whole-word matches are ranked
  first. Short words do not match the middle of longer ones.
- **The tool's description says exactly that**, and says which fields it searches.
- **Results carry `total` and `truncated`** (section 6).
- **Where the app has its own search, the tool uses the same code**, so the person and the
  assistant find the same things.

## 8. Guides and content for the assistant

- **The project's user guides are open to the assistant through a tool**, as clean Markdown. No
  MyST, reStructuredText or template markup reaches the assistant. Cross-references become page
  paths that the same tool accepts.
- **Every tool that takes a path accepts the URLs the server hands out**, with or without
  slashes at either end.

## 9. Prompts and resources

Both are part of the MCP specification and are not deprecated. Claude, Cursor and VS Code
support them. Whether ChatGPT does is unconfirmed. django-mcpz does not serve them yet.

- **Until it does, everything is a tool.** Something the person might choose to start, such as a
  kind of lesson, is listed by a tool so the assistant can suggest it.
- **When it does, a project offers those starting points as prompts as well**, so the person can
  pick one from the client's menu. The tool stays, because an assistant cannot start a prompt
  itself.
- **Guides stay a tool.** In most clients the person, not the assistant, attaches a resource, and
  an assistant has to be able to look things up mid-conversation.

## 10. Server instructions

- **Instructions say what the server is for, what the assistant must ask before changing
  anything, and anything it must never do.**
- **Every rule in the instructions has a test** that the tools make it possible to follow. An
  instruction that relies on data the server does not return is a bug.

## 11. Testing

- **Every tool has tests for valid input, invalid input, an id that is not the person's, and,
  for changing tools in a project that offers Read-only, a call with Read-only access.**
- **One test reads `tools/list` and checks every tool** against section 2: a title, its
  annotations, an `outputSchema`, and a limit on every list and free-text field.
- **Before a server's first release, and after any release that changes its tools, it is tested
  through a real client over HTTP** against this list:
  1. Discovery and sign-in from a client with no prior setup.
  2. The consent page: the redirect host shown, and the right name-source badge for a published,
     a local and a self-registered client.
  3. Every tool with valid input, invalid input and edge cases.
  4. Read-only, where the project offers it: every changing tool refused with a message the
     person can act on.
  5. An approval that is never used: it never appears as a connection.
  6. Disconnect: the access and refresh tokens are refused at once.
  7. Undo, where the project has it: the assistant is told what was undone.
  8. Everything the server instructions promise is possible with the tools.

  The test runs on a demo account. Every record it makes is named so it can be found and
  removed afterwards, and it is removed.

## 12. Guidelines, not fixed rules

A rule here may be broken when following it would make the server worse for the person using
it. The reason is written down where the exception is made: in the tool's docstring, or in an
ADR when it shapes more than one tool. Then this document is updated, if the exception shows the
rule is wrong.

## Project additions

<!-- Rules that apply to this repository only. Leave empty when there are none. -->

---

**Version**: 1.0.0
