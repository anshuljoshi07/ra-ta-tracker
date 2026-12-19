# RA/TA outreach tracker

A one-page tracker for RA, TA, grader and developer outreach at UIUC. It lists every target and the email drafted for each. You can mark emails sent, log follow-ups and replies, and see who is due a follow-up.

The target data in `data.json` is encrypted (AES-GCM, PBKDF2-SHA256), so the page asks for a passphrase on first load. Your progress is saved in your browser (localStorage). Use **Backup / restore** to copy progress between browsers or to and from the Claude-hosted copy.

## Deploy on GitHub Pages
1. Create a new repository on GitHub, for example `ra-ta-tracker`.
2. Upload every file in this folder (`index.html`, `data.json`, `.nojekyll`, `README.md`, `encrypt_data.py`) to the repo root, then commit.
3. Go to **Settings > Pages > Build and deployment**. Choose **Deploy from a branch**, branch `main`, folder `/ (root)`, and save.
4. After a minute the site is live at `https://<your-username>.github.io/ra-ta-tracker/`.

## Change the passphrase or update targets
Keep a plain copy of the data off GitHub. Re-encrypt it with `python3 encrypt_data.py plain_data.json "new passphrase"`, then commit the new `data.json`.
