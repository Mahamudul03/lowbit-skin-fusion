# Security and Safety Policy

## Supported version

Security and safety fixes are applied to the latest repository release.

## Reporting

Do not open a public issue for vulnerabilities involving sensitive data, credentials, patient information, or unsafe medical behavior. Contact the maintainer through the private address added before public release.

## Sensitive assets

This repository must not contain:

- patient images or identifiers;
- raw or restricted metadata;
- credentials, tokens, or private storage URLs;
- local split manifests with absolute paths;
- checkpoints whose redistribution rights are unclear.

## Medical safety

The software is not a medical device. A result that could cause users to treat predictions as clinical advice is a safety issue even when the code is technically correct.
