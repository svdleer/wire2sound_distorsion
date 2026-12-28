# Codec-transition emulation

This is an offline model of the playback transition. The source payload is the extracted `doorbell_ring.wav.g711`.

## Valid ring_info row

```text
ring_info.type -> G.711 μ-law
loader          -> doorbell_ring payload
decoder mode    -> μ-law
sample rate     -> 8000 Hz
result          -> doorbell_correct_g711_ulaw.wav
```

## Missing or wrong ring_info row

```text
ring_info lookup -> DB_RET_NO_RECORD / invalid type
decoder mode    -> fallback/default path
possible result -> PCM16 or A-law interpretation
```

The source has a PCM16-looking RIFF header but a G.711 μ-law payload. If the database-derived type is missing and the header/default path selects PCM16, the same bytes become half-duration, distorted PCM.

## Outputs

- `doorbell_correct_g711_ulaw.wav`
- `doorbell_wrong_alaw_fallback.wav`
- `doorbell_wrong_pcm16_fallback.wav`
- `doorbell_codec_transition_3s.wav` (synthetic: correct decoder for 3 seconds, then PCM16 fallback)

This isolates the codec-transition hypothesis. The exact numeric `ring_info.type` enum still needs to be mapped from the ARM call site, but the source/header mismatch and the DB-derived ring-type path are now represented.
