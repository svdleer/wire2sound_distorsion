# ring_info flow test
Offline SQLite test using extracted Firmware B audio resources. No device access.

## missing-table

- list query: failure, `no such table: ring_info`
- upload registration: failure, `no such table: ring_info`
- built-in playback resource exists: `True`; bytes=10022

## populated-table

- list query: success, rows=18
- upload registration: success, row=(100, 'preview-0s8.wav', 6444, 1, '/home/app/ring')
- built-in playback resource exists: `True`; bytes=10022

## Interpretation

The missing table blocks list and upload-registration operations. The fixed bundled doorbell resource remains present independently. Therefore `ring_info` is mandatory for custom-ring metadata/registration, but this test alone does not prove that fixed-resource playback requires a database row.
