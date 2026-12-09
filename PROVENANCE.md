# Versioned publication and evidence

Wiktor Tomasik · edition 2026.11.03

[Current study](https://pixedar.github.io/projects/self-awareness/attention-reader/study/index.html) · [Reader](https://huggingface.co/Pixedar/jspace-strange-loop) · [Curated evidence](https://huggingface.co/datasets/Pixedar/jspace-strange-loop-evidence) · [Space](https://huggingface.co/spaces/Pixedar/strange-loop-in-j-space).

The publication record fixes the source version and the numerical evidence by checksums. A signature under the creator's existing signing key verifies the record's integrity. The reference c8 weights are preserved; later recorded variants are labelled separately. Counts of stored reference comparators must not be presented as independent replications.

This edition has no newly minted DOI. No new Zenodo record or automatic GitHub deposit is created. DOI 10.5281/zenodo.18200415 refers to a separate, earlier brain-connectivity publication by Wiktor Tomasik and is not the DOI of this dataset.

Use CITATION.cff for citation and AI_POLICY.md for reuse preferences and their legal limits. A signed version tag and publication-record files identify this edition once finalized. Signatures, source timestamps and checksums do not themselves prove scientific validity or exclusive ownership of an idea.

## December 2026 update

The signed tag `v4.1` changes the presentation only: the README, two figures, the agent instructions and the links to the renamed repositories. The measurements, the reader weights and the signed 3 November record are unchanged. The scripts that managed rented GPU machines were removed from the current tree; they remain in the history at tag v4.0.2. `SHA256SUMS` lists the repository files as of release v4.0.2 (19 October 2026).

## Dated public records

- Signed tags, with the dates recorded in the signed tag objects: v1.0 on 13 October 2026, 00:56 CEST; v2.0 on 13 October, 16:00; v3.0 on 14 October, 19:56; v4.0 on 19 October, 03:53; v4.0.1 on 19 October, 03:56; v4.0.2 on 19 October, 09:42; study-2026-11-03 on 3 November, 23:38 CET.
- GitHub records the creation of this repository on 12 October 2026.
- 6 December 2026, 20:30 UTC: Software Heritage archived this repository, snapshot `swh:1:snp:a14d08a096df4daa932309c919d37b3517705141`.
- Hugging Face commit dates: the Space `strange-loop-in-j-space` from 8 October 2026, the reader weights from 1 November 2026 and the curated evidence from 3 November 2026.
- The study continued in [inward-cognition](https://github.com/Pixedar/inward-cognition), first released on 5 November 2026.

## Fixed source and data

[Signed source edition](https://github.com/Pixedar/self-modeling-observer/tree/study-2026-11-03). `PUBLICATION_RECORD.json` pins the scientific source commit and evidence-data commit, with both numerical archive hashes. Its signature is `PUBLICATION_RECORD.json.sig`; `PUBLICATION_SIGNER.pub` is also associated with the public GitHub account key list. Run `python verify_publication.py` to verify the signed record. The data checks are described in `attention_reader/README.md`.
