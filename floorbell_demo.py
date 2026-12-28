#!/usr/bin/env python3
"""Offline floor-bell emulator showcase.

No device access. No production database access. This demonstrates the
observed event/database/codec flow and writes human-readable traces.
"""
from __future__ import annotations
import argparse
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDIO = HERE / 'audio/firmware_b_correct_codec.wav'
WRONG = HERE / 'audio/wrong_codec_pcm16.wav'
TRANSITION = HERE / 'audio/codec_transition_demo.wav'

SCENARIOS = {
    'missing-table': {
        'db': 'missing', 'type': None, 'decoder': 'PCM16 fallback',
        'result': 'ring_info lookup fails; wrong/default decoder can be selected'
    },
    'correct-row': {
        'db': 'present', 'type': 'G711_U', 'decoder': 'G711 μ-law',
        'result': 'ring metadata and decoder agree'
    },
    'wrong-type': {
        'db': 'present', 'type': 'G711_A', 'decoder': 'G711 A-law',
        'result': 'row exists but decoder type does not match the μ-law payload'
    },
    'wrong-dir': {
        'db': 'present', 'type': 'G711_U', 'decoder': 'G711 μ-law',
        'result': 'metadata points at the wrong file directory'
    },
    'wrong-size': {
        'db': 'present', 'type': 'G711_U', 'decoder': 'G711 μ-law',
        'result': 'metadata size does not match the audio file'
    },
}

def trace(name: str) -> list[str]:
    s = SCENARIOS[name]
    lines = [
        f'SCENARIO: {name}',
        '  0.000  doorbell event received from MCU',
        '  0.010  indoor event handler selects doorbell ring resource',
        f'  0.020  ring_info state: {s["db"]}',
    ]
    if s['db'] == 'missing':
        lines += [
            '  0.021  SQL error: no such table: ring_info',
            '  0.022  DB_RET_NO_RECORD returned to ring-management path',
            '  0.030  decoder type falls through to default/header path',
        ]
    elif name == 'wrong-dir':
        lines += ['  0.021  row returned: type=G711_U dir=/home/app/ring',
                  '  0.030  audio path lookup fails: expected /home/app/audio']
    elif name == 'wrong-size':
        lines += ['  0.021  row returned: type=G711_U size=1',
                  '  0.030  file metadata validation mismatch']
    else:
        lines += [f'  0.021  row returned: type={s["type"]}',
                  f'  0.030  decoder selected: {s["decoder"]}']
    lines += [
        '  0.040  loadWavAudioDataFromRam(doorbell_ring)',
        '  0.050  scheduler enters playback transition',
        f'  3.000  result: {s["result"]}',
    ]
    return lines

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('scenario', nargs='?', choices=['all', *SCENARIOS], default='all')
    args = ap.parse_args()
    names = list(SCENARIOS) if args.scenario == 'all' else [args.scenario]
    out = []
    for n in names:
        out += trace(n) + ['']
    text = '\n'.join(out)
    print(text)
    (HERE / 'demo-trace.txt').write_text(text, encoding='utf-8')
    if AUDIO.exists() and WRONG.exists() and TRANSITION.exists():
        print('WAV outputs:')
        print(f'  correct:   {AUDIO}')
        print(f'  fallback:  {WRONG}')
        print(f'  transition:{TRANSITION}')

if __name__ == '__main__':
    main()
