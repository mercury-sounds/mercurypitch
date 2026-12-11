# Brief: generate Lesson 7's 79 final lines (ElevenLabs), and download them

The owner said yes to generating Lesson 7's final voices on 11 December ("Yes generate voice, ofc").
Your job is all 79 lines, Merc's 58 and Tavi's 21, and nothing else. Lesson 6's were made the same
way on 28 November (`$S/briefs/l6-voices-generate.md`).

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
V = $S/l7film/voice-takes

## What you have
- `V/batch.json`: all 79 lines in script order (`id`, `who`, `host`, `voice`, `voice_id`,
  `chars`, `text`).
- `V/ledger.jsonl`: empty. Append one JSON object per generation call.
- `V/takes/`: empty. The downloaded takes go here as `<id>.mp3`.

## The calls
Load the ElevenLabs tools with ToolSearch:
`select:mcp__ElevenLabs__creative_generate_speech,mcp__ElevenLabs__creative_get_flow_run_status`.
If they do not load, stop at once and say so. Do nothing else.

For each of the 79 lines, in `batch.json` order, make exactly one call to
`creative_generate_speech` with:
- `prompt`: the line's `text`, copied exactly from `batch.json`. Keep every character, quotes and
  punctuation included. Add nothing, not even the line's id.
- `model_id`: `eleven_v3`.
- `voice_id`: the line's own `voice_id` from `batch.json`:
  - Merc's lines take `Ivp5Jej5rXt8Jl5NLW1B` ("Merc V1 Gentle Whimsical D2");
  - Tavi's lines take `XYny48LKIm88HHO5LW6u` ("Tavi - Orange Merc (recreated)").
  Check the voice on each call against the line's `host`.
- `flow_id`: `YmvpZYopfZwUxvEpeF4Q`, the flow named "Find Your Pitch, Lesson 7 final voices". It holds
  both hosts' lines.
- `generations_count`: 1. The owner's production takes one take per line, and the approved spend
  assumes it.
- No `estimate_only`.

Each call costs credits: about one credit per character, 5,607 in all (Merc 4,797, Tavi 810).
- **Never call twice for the same line**, not even after an error or a timeout. A second call
  starts, and charges for, a second generation.
- If a call returns an error or no `session_id`, write it in the ledger with `"error"` and do not
  retry it. The director decides about retakes.
  - If the error says the credits have run out, or that the action is not permitted, stop there.
    Make no more calls, and hand back what is done.
  - Otherwise go on to the next line.
- Several calls may go in one message, up to about 14. After each message's results, append one
  ledger line per call before you make any more:
  `{"id":"<line id>","host":"<Merc|Tavi>","flow":"YmvpZYopfZwUxvEpeF4Q","node":"<node_id>","session":"<session_id>","credits":<n>}`

## Download
- Poll `creative_get_flow_run_status` with the flow id and at most 20 `session_ids` per call.
  Wait the `poll_after_seconds` it gives between calls, until each batch is `all_completed` or
  `has_failures`.
- Each generation's `content_url` holds its session id in its path. Download each one to
  `V/takes/<line id>.mp3` with `curl -sS --fail --retry 3`.
- The links expire about two and a half hours after they are made, so download each batch as soon
  as it completes.
- Check every file with `ffprobe -v error -show_entries format=duration -of csv=p=0 <file>`. Its
  duration must be over 0.5 s.
- When all 79 are in, or you stop, write `V/report.md`:
  - each line's id, host, characters, duration in seconds, and any problem;
  - the credits spent, as the sum of the ledger's `credits`.
  An import agent waits for this file.

## Rules
- Write only inside V: the ledger, the takes and `report.md`.
- Touch nothing else. Use no other ElevenLabs tool: no voice design and no other generation.
- No commits or pushes. Never production.

## Hand back
- How many of the 79 were generated and downloaded, and the credits spent (per host and in all).
- Every line with an error, a failed download or a duration under 0.5 s, by id.
- The path of `V/report.md`.
