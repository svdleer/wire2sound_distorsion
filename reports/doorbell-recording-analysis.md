# Doorbell recording analysis

Source: `doorbell.m4a`

Converted for analysis to 8 kHz mono PCM16.

```text
duration: 15.721 s
source codec: AAC-LC, 48 kHz stereo
analysis codec: PCM16, 8 kHz mono
```

## Detected active intervals

- 1.10s–1.90s
- 5.20s–5.70s
- 10.40s–11.20s
- 13.00s–13.20s
- 13.30s–14.30s
- 14.40s–15.30s

## Measured transitions

- 1.80s → 1.90s RMS 558 → 164
- 11.10s → 11.20s RMS 585 → 152
- 12.90s → 13.00s RMS 75 → 582

## Source-envelope matches

- 14.40s correlation 0.922
- 4.90s correlation 0.872
- 14.30s correlation 0.856
- 1.00s correlation 0.841
- 10.30s correlation 0.818
- 0.90s correlation 0.799
- 10.20s correlation 0.796
- 1.10s correlation 0.791

## Interpretation

The recording contains repeated floor-bell-like bursts around 1.0s, 4.9s, 10.3s, and 14.4s. The first bursts have a stable zero-crossing profile near 0.15. The late burst contains higher zero-crossing values around 0.18–0.23 and a strong RMS change, which is consistent with a decoder/codec transition rather than a different bundled source file.

This supports the runtime hypothesis: the event path changes decoder/type state during playback, and a missing or invalid `ring_info` row can supply the wrong type/default at that transition. It does not prove the exact numeric type mapping; that still requires the ARM call-site trace.
