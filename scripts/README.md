# Rebuilding the public package

The source of professional facts is profile_data.json. Update it only with owner-confirmed information; a course or paused programme must not become an awarded degree. README.md is the public portfolio narrative. PUBLIC_FACTS.md records provenance without exposing private source documents.

1. Install the pinned Python requirements. Run python generate.py for all four deterministic portrait artworks.
2. Run python scripts/build_profile.py for CV/résumé HTML, the text CV and four original film scenes.
3. With Playwright and Chromium available, run node scripts/render_profile.cjs to print the PDFs and capture film frames. PROFILE_CHROMIUM may select an installed Chromium binary.
4. With FFmpeg available, run python scripts/build_media.py to encode the original20-second H264 film, GIF preview and poster.
5. Run python -m unittest -v test_generate.py test_public_package.py.

The generated documents and media are committed so GitHub visitors do not depend on a rendering service or build. build/ is local intermediate material. No private LinkedIn export or Gmail certificate original belongs in this repository. Do not fetch brand assets at profile runtime; the approved local asset is retained with provenance.

GitHub supports pictures, Markdown links and animated GIFs in READMEs. The MP4 is linked as a file, rather than pretending that GitHub accepts an arbitrary HTML video player. To display README.md on the user’s main profile, the repository must be public and named exactly HephzibahBehulah under the HephzibahBehulah account. Renaming this existing repository preserves history and its local relative asset links. The current integration cannot create/rename repositories (HTTP403); that specific account setting requires the owner.

## Gold portfolio

Run `python scripts/build_portfolio.py` for the standalone page and source-backed model comparison. Run `node scripts/test_portfolio.cjs` for browser interactions and responsive bounds (requires Playwright and Chromium). `node scripts/record_portfolio.cjs` records the real local UI, excluding account/email sessions. Certificate excerpt regeneration requires an owner-local source manifest passed to `prepare_credential_excerpts.py`; no private manifest belongs in Git. Preserve CNAME.

`portrait-designs.js` provides 100 browser-rendered treatments from the original photo. The portfolio browser test checks all 100 outputs are distinct, navigation wraps, shuffle changes the design, PNG download works, and the original photo can be restored.
