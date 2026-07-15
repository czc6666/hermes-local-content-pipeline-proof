# Local AI Content Pipeline — Project 40573755 proof

A small, executable proof prepared specifically for Freelancer project **40573755**. It demonstrates two risky local-processing primitives before a bid is placed:

1. SQLite-backed SHA-256 inventory claims the same source only once.
2. Validated Minimax-style hook JSON maps to deterministic FFmpeg clip jobs.
3. FFmpeg renders a real H.264/AAC `1080×1920` vertical clip and `ffprobe` verifies the result.

## Verified locally

```text
$ pytest -q
...                                                                      [100%]
3 passed in 2.54s
```

## Proposed architecture

```text
500 GB local drive
  → Hermes file scanner
  → SQLite inventory (source hash, status, attempts, output manifest)
  → local audio extraction
  → local faster-whisper transcript
  → Minimax API (strict hook JSON only; no media upload)
  → JSON schema validation
  → FFmpeg render queue
  → Ready-to-Publish folder + manifest
  → n8n webhook (metadata and authorized media handoff)
  → YouTube / Instagram / X
```

### Reliability boundary

- Local video stays local until an explicitly authorized publishing step.
- Each stage is idempotent and persists state; restart does not duplicate uploads.
- n8n receives a signed job manifest, not unrestricted filesystem access.
- Social publishing is staged platform by platform because API approval and media rules differ.
- The first milestone is an architecture/scoping pack plus one local proof, **not** a false promise to productionize all three social APIs for AUD 250.

## Honest effort split for the full system

| Workstream | Estimate |
|---|---:|
| Local indexing, transcription, Minimax JSON contract, FFmpeg renderer | 20–28 h |
| n8n orchestration, retries, webhook security, first publisher | 12–18 h |
| Additional social publishers and acceptance testing | 12–20 h |
| Documentation, recovery drills, MacBook performance tuning | 6–10 h |

Total: **50–76 hours**, depending on API access and source-video variability.

## Proposed paid first milestone

**AUD 250 fixed / 3 days**

- verified architecture and data contracts;
- SQLite schema and state/retry policy;
- runnable local proof using a client-owned sample;
- Minimax prompt/JSON schema;
- FFmpeg output and machine-verification receipt;
- n8n handoff contract;
- full implementation estimate and risk register.

This scope fits the posted budget. Full 500 GB processing and multi-platform production publishing should be a separately accepted follow-on milestone.
