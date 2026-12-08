# One Sentence That Fixes Coding Agents

[![make.fun competition](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/satsuki-sys/one-sentence-that-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/satsuki-sys/one-sentence-that-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program for the [make.fun](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) bounty **"One Sentence That Fixes Coding Agents"**. It writes one system-prompt line for AI coding agents to `/output/entry.txt`.

## The sentence

> Before saying a task is done, run the tests it touches and report their result; name each thing you could not run or verify instead of implying it passed.

It targets the broken verification loop: agents declaring work done without running the tests, and silently implying unverified work passed. The line names the exact behavior (run the tests the change touches, report the result) and closes the loop the agent would otherwise skip (name what could not be run or verified, instead of implying it passed). Paste-ready for a system prompt or `CLAUDE.md`, unchanged.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when set). Standard library only, deterministic. The entry is 154 characters, inside the 1–200 character gate.

## Referral

Built with [make.fun](https://make.fun/r/27qytqes) — referral code `27qytqes`.

## License

MIT — see [LICENSE](LICENSE).
