# The One Reply That Ends Any Group-Chat Argument

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/nidieys9-cell/group-chat-reply-01/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/nidieys9-cell/group-chat-reply-01/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

## Entry

> Silence gets pizza. Next reply hosts Christmas, cooks, and explains this to Grandma.

One message, 13 words, 84 characters, inside the competition's 25-word /
280-character gate. `main.py` writes the fixed line to `/output/entry.txt`
(UTF-8, no trailing newline), validating the single-line, word-count, and
character-count gates — plus rejecting tabs and leading/trailing
whitespace, which would silently inflate the character count — before
writing and reading the file back to verify.
No network access, no randomness — every run is byte-identical.

## How it was chosen

The line was picked from a 36-candidate pool in two elimination rounds.
Round one scored every candidate on relatability, originality, and
one-line ending power, cutting pure recaps that comment on the fire
instead of putting it out, and saturated frames (mom entering the chat,
screenshots, muting, "you're just hangry"). Round two refined the
survivors' wording — hook in the first three words, punch word last, no
filler. The finalists were dinner legally outranking every opinion in the
thread, Dad falling asleep mid-argument as a binding family ruling, the
argument secretly being about 2019, replies restricted to haikus, and
Grandma printing the chat to annotate it in pen.

The winner is a reply trap: silence is rewarded with pizza, while the
next person to type volunteers to host Christmas, cook, and explain the
whole thread to Grandma. Replying suddenly costs more than stopping, so
the chat ends the only way group chats ever actually end — nobody wants
to be the next message. The escalation runs pizza, hosting, cooking, and
finally Grandma, with the strongest word saved for last.

## Run it

```sh
python3 main.py                                  # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/group-entry.txt python3 main.py  # local check
```

Requires Python 3, standard library only.

## License

MIT — see `LICENSE`.
