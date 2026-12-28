# Offline floor-bell emulation

This is a deterministic behavioral emulation using the extracted indoor firmware resources and the previously validated function mappings. It does not modify or contact a device.

## Audio result

The bundled `doorbell_ring.wav.g711` source is byte-identical in both firmware packages:

`84f250d1b767fca753e51a5506366e0e2605cfc901e19f7c01a4fe322a09ae9d`

Current package hash: `84f250d1b767fca753e51a5506366e0e2605cfc901e19f7c01a4fe322a09ae9d`. The decoded WAV files therefore contain the same audio samples.

## Flow

The MCU event and indoor playback path are separate from the custom ringtone database path. The built-in floor-bell resource is present in both images. The `ring_info` database is used for capabilities, ring-file listing, and upload metadata.

## What is wrong

The concrete failure is the missing SQLite table `ring_info` in the indoor persistent database. The logs show `no such table: ring_info`, followed by `sdkSaveRingFile` and `netClientUploadRingFile` failures. That prevents uploaded ringtones from being registered. It does not show corruption of the bundled `doorbell_ring.wav.g711`, which is identical across both packages.

The emulator cannot prove from static files alone whether a built-in default ring is played after the database lookup fails. That requires one live event trace or a full hardware-stubbed ARM execution. It does show that the database failure occurs in the list/capability/upload path, before a custom ringtone can be registered.

## ring_info data and mandatory fields

The table schema is:

```sql
create table ring_info(
  id integer primary key,
  name text,
  size integer,
  type integer,
  dir text
);
```

The previous firmware log does not contain a valid populated `ring_info` database. It shows the same missing-table failure, so there is no previous database to copy directly. I created a lab-only fixture from the previous firmware's 18 bundled audio files:

```text
ring_info_v118_fixture.sqlite
SHA-256: ef233459868062395c9ef0639bf3fcdd52e15057995338f4c4b597870f342f44
```

The fixture maps each file to the fields the list/upload path needs:

```text
id    slot/record identifier
name  file/display name
size  byte size used for metadata and validation
type  ring category; the built-in fixture uses type 0
dir   filesystem directory; fixture uses /home/app/audio
```

This shows what `ring_info` supplies to the list and registration path. A missing table makes `SELECT * FROM ring_info` fail before those fields can be returned. It does not prove that the fixed built-in playback path requires a row, so that still needs a live event trace or a hardware-stubbed run.

## Firmware difference

- The audio resource is unchanged.
- The loader, scheduler, decoder, DSP wrapper, and event-handler addresses moved between builds.
- Both builds contain the same `ring_info` schema string, so the missing table is a persistent-database/schema initialization problem, not an absent schema definition in the firmware.
- The two firmware versions use different internal function layouts, but the observed failure remains the database operation.

## Generated files

- `doorbell_ring_v118_decoded.wav`
- `doorbell_ring_v122_decoded.wav`
