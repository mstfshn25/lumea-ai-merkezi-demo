# LUMEA × AI Merkezi

This small public demo pairs a render-file check from the LUMEA workflow with the short handoff notes used in AI Merkezi. It runs locally with Python 3.9 or later.

## Check a render

After accepting a render, record its SHA-256 digest alongside the review notes. Run the same check after copying the file or handing the job to another person. This catches changes to the file's bytes. Visual quality still needs a separate review.

```sh
python render_digest.py furniture.png
python render_digest.py furniture.png --expect YOUR_RECORDED_SHA256
```

For a quick trial, use `README.md` as the input file. The command works with PNG, EXR, BLEND or any other nonempty file. A match exits with code 0. A mismatch or unreadable file returns a nonzero code.

## Hand off the result

Copy [the handoff template](HANDOFF.md) into your job notes. Record the filename, the digest from the accepted version, what you checked and the next open question. The next reviewer can verify the copy before spending time or model quota on another render.

The full LUMEA render system, model and AI Merkezi workspace are developed privately. This repository contains the standalone example and template.
