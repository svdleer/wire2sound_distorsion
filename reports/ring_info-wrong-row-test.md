# ring_info wrong-row emulation

This is a schema/metadata model, not a live-device write.

## good

- row: `(11, 'doorbell_ring.wav.g711', 10022, 0, '/home/app/audio')`
- result: visible and metadata matches; row is usable by the ring-management path

## wrong_type

- row: `(11, 'doorbell_ring.wav.g711', 10022, 1, '/home/app/audio')`
- result: hidden from type=0 ring list; upload/list path cannot select it

## wrong_dir

- row: `(11, 'doorbell_ring.wav.g711', 10022, 0, '/home/app/ring')`
- result: visible but directory points outside expected audio path; loader lookup fails

## wrong_name

- row: `(11, 'missing.wav.g711', 10022, 0, '/home/app/audio')`
- result: hidden from type=0 ring list; upload/list path cannot select it

## wrong_size

- row: `(11, 'doorbell_ring.wav.g711', 1, 0, '/home/app/audio')`
- result: visible but size metadata 1 != actual 10022; validation/transfer may fail

## Meaning

The `type`, `name`, `size`, and `dir` fields are all operational metadata for list/registration. A bad row can hide a ring, point the loader at the wrong file, or fail size/path validation. This does not alter the bytes of the fixed bundled audio resource.
