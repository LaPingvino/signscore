# Corpus records

One JSON record per documented video, following
[docs/video-collections.md](../docs/video-collections.md): register the
collection in `data/collections.json` first (licence checked at the
source, `allowed_use` decided), then write records here that link to the
video. The video itself lives here only when the collection's licence
permits redistribution and signer consent for that is recorded —
publicly viewable is not a licence.

`_template.json` is the shape; `tools/validate.py` enforces it. The
first real record is the ASL Conversation 1 teaching video, transcribed
in full in [examples/asl-conversation-1.md](../examples/asl-conversation-1.md).
