# Look up the docs before running code

[English](docs-first.md) | [简体中文](docs-first.zh-CN.md)

ITASCA documentation comes in many kinds and many versions: five engines, several versions of each, and for every one of them commands, the Python API, FISH intrinsics and reference pages (contact and constitutive models, range elements, plot items). The same thing is often spelled differently from one engine or version to the next, and what an agent remembers is a mixture of them all. Having the agent look up what it is about to use, in the docs of the engine and version it is running, is an effective way to reduce hallucinated commands.

## Ask it to look up before it writes

```text
Before you write a command, a Python call or a FISH function, look it up in the
documentation tools and use the spelling you find there. When the engine
rejects something, look it up again instead of trying another spelling.
```

The agent searches by keywords with `itasca_query_doc`, which covers all four kinds of documentation at once, and reads the page a hit points to with `itasca_browse_doc`.

Which engine and version it is connected to, the agent finds out by itself: `sys.executable` in the engine's Python is the path of the engine program, such as `...\Itasca Software Subscription\exe64\pfc3d9_console.exe`. With no engine running, say which ones you are writing for; the version defaults to 9.0, the Subscription release.

## In a skill

A skill does not have to carry command syntax: the documentation tools hold it for each engine and version. Write what to do and which quantities matter, name what to look up (for example, the properties of the contact model in use), and leave the spelling to the lookup. The skill then stays valid across engines and versions.
