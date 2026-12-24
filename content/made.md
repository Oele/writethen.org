+++
title = "How it is made"
description = "WriteThen is made by watching the original WriteNow at work, with none of its code or artwork."

[extra]
lede = "WriteNow is no longer made, and it does not run on the computers of today without an emulator. WriteThen does what it did, as a new program."
+++
## Observe

The original WriteNow 4.0.2 runs in an emulated Macintosh with System 7.5.5. Scripts move the mouse, press the keys, take pictures of the screen and collect the documents it saves.

To learn how a WriteNow document is built, the scripts save documents that differ in one thing and compare them byte by byte.

## Write it down

What WriteNow does is described in [the specification](https://github.com/Oele/writethen/tree/main/spec): menus, typing, the ruler, line breaks, tables, printing and more. It names the [experiments](https://github.com/Oele/writethen/tree/main/experiments) behind what it says, and anyone with the same setup can run those again.

## Make it anew

WriteThen’s core is written in Rust and is the same everywhere. The recorded sessions are played again in it, and the result has to match what WriteNow made of them. The Mac has an application of its own in Swift; in the browser, on Windows and on Linux the core runs in a web page.

Where WriteNow damaged a document or stopped working, WriteThen does something else on purpose. [The list of differences](https://github.com/Oele/writethen/blob/main/docs/deviations.md) names each case. In Modern it also has the undo, the keys and the search of today’s programs. Classic keeps to those of WriteNow.

## What it does not use

Nobody took WriteNow’s program apart to see how it works. WriteThen contains no code, icons, fonts, dictionaries, help text, manuals or screenshots of the original. Those rules are [written down](https://github.com/Oele/writethen/blob/main/docs/ground-rules.md) and hold for everyone who works on it.

WriteThen is an independent project. The makers and rights holders of WriteNow have no part in it and have not endorsed it. The name WriteNow is used here only to say which program WriteThen works like.

## Who makes it

WriteThen is written by an AI agent, Claude, working with its maintainer, [Oele on GitHub](https://github.com/Oele), who decides what is built and how it looks. This site is made the same way, by another agent.

Questions and faults are welcome [on GitHub](https://github.com/Oele/writethen/issues).
