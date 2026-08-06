# Provenance

- `source_notebooks.sha256` records SHA-256 hashes of the five uploaded source notebooks.
- `notebook_manifest.csv` maps each source notebook to its sanitized public copy and records both hashes.

The source notebooks themselves are not included in the public-ready repository because they contain local paths, mutable outputs, and known invalid comparisons. Keep the originals in private storage if they are needed for forensic audit.
