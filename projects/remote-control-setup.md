# Running Claude Code from a phone: our Remote Control setup

> **What this is:** how one non-engineer runs Claude Code on an always-on Mac and works with it from a phone and a tablet. The settings below are annotated examples, not copies of ours. Check each one against the current Claude Code docs before you use it, because these features change often.

## The shape
- **An always-on Mac** (a small desktop that never sleeps) holds the project folder, the hooks and the scheduled jobs. Claude Code runs there.
- **The phone** (the Claude app) is where the owner talks, mostly by voice. Remote Control connects the app to sessions running on the Mac.
- **A tablet**, through a remote-desktop app over a private network (a mesh VPN), handles the rare moments that need the Mac's own screen: a first-time trust prompt, a sign-in, an Allow dialog.
- **Claude's projects beta** (optional) adds a cloud coordinator that the owner talks to, which starts threads on the Mac ([projects-beta-loop.md](projects-beta-loop.md)).

## Settings that mattered (annotated examples)
```jsonc
// user settings.json (example)
{
  "remoteControlAtStartup": true,          // every session can be reached from the app
  "hooks": { "SessionStart": [ /* a start page: where we are, what's open */ ] }
}
// project .claude/settings.json (example)
{
  "autoMemoryDirectory": "<one shared memory folder>",   // every session in the project shares memory
  "permissions": { "deny": ["Edit(<raw captures folder>/**)", "Read(<private folder>/**)"] }
}
```
- **Always reachable:** a login item starts the Claude app, and a small supervisor (a launchd job) keeps `claude remote-control --name "<a name you'll recognise>"` running in the project folder, restarting it after updates. Tested by restarting the Mac from the tablet, then reaching a fresh session from the phone with nothing open on the Mac.
- **Trust the folder once by hand.** Remote Control refuses a folder that hasn't been trusted interactively ("Workspace not trusted").
- **Auto mode plus the sandbox.** Sessions run in auto mode inside Claude Code's sandbox. Writes are allowed only to the project folder and a few others, and network access goes through an allowlist. This is what makes it safe to say yes from a phone without reading every command.

## Sandbox limits we hit (and what we do instead)
| Limit | What we do |
|---|---|
| GitHub sign-in fails inside the sandbox (a certificate check) | The owner signs in once from their own Terminal, or a cloud session pushes through the Claude GitHub app. Don't route around the sandbox. |
| Some home folders are read-only (Desktop, `~/.config`, the user-level skills folder) | Handoffs and new files go in the project folder. Anything outside it is staged, and the owner installs it with one command. |
| Process lists hide other processes, and `kill -0` reports live processes as gone | Check a job's state through the scheduler's own status command, never `ps` or `kill -0`. |
| A nested `claude -p` inside the sandbox fails every SessionStart hook | Test hooks in a real session, not from inside the sandbox. |
| Writing the LaunchAgents folder is refused | Stage the file. The owner installs it with one command. |
| `Write(path)` deny rules aren't enforced in headless runs | Use `Edit(path)` deny rules, plus a diff check afterwards. |

## How we learned the setup
- **One capability at a time, each with a test the owner could run from the phone:** first reach a session, then survive a restart, then a start page, then shared memory.
- **Every limit was measured, never assumed,** and filed as a dated note, so the next session doesn't rediscover it. More than once a "broken" thing turned out to be the sandbox hiding it.
- **The owner is never the courier.** When a step must happen outside the sandbox, Claude stages everything and gives one complete step: where to go, what to type, and how the owner will know it worked.
- **A rethink comes when a new capability arrives,** not on a schedule. When Remote Control and the projects beta shipped, older workarounds (a chat bot relay, a publish loop) were retired.

## How a day works
1. **The owner talks to the coordinator by voice from the phone:** "where are we", "take this", or a new idea. The coordinator starts threads on the Mac, or answers from the state file.
2. **Each thread starts with pickup and ends with a wrap.** If the owner goes quiet for 45 minutes, a fork of the thread wraps it anyway ([sitting-wrap.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/wrap/sitting-wrap.md)).
3. **Long threads roll over** at 400K tokens of context ([rollover.md](https://github.com/aurison2000-bot/Mind-meld-methods/blob/main/wrap/rollover.md)).
4. **Anything that needs the owner** (a yes, a sign-in, a taste call) lands on one waiting list, and the thread ends with "needs you:".
5. **Voice typing garbles names,** so Claude matches odd words by sound against the project's own terms and keeps a list of the common mishearings.

## What we'd tell someone starting
- Get Remote Control surviving a restart before building anything on top of it.
- Put the sandbox on from day one. Its limits are cheaper than a phone-approved command you didn't read.
- Keep a dated "facts about this machine" note, and check it before declaring anything broken.
