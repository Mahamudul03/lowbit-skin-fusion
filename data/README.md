# Local Data Directory

Dataset files are not included and must not be committed.

Create a local manifest with:

```bash
python scripts/prepare_manifest.py \
  --metadata /path/to/metadata.csv \
  --image-root /path/to/images
```

The generated `split_manifest.csv` and `split_summary.json` are ignored by Git. Keep the manifest immutable for matched experiments and record its SHA-256 in every report.
