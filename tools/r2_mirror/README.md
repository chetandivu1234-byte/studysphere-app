# StudySphere PDF mirror on Cloudflare R2

A **download fallback** for the app. Right now every PDF is fetched from GitHub
release assets only; if GitHub is slow, every download is affected. This mirrors
the same 7,760 files (~11 GB) to **Cloudflare R2** so the app can try GitHub
first and fall back to R2.

R2 is the right tool here: **egress (downloads) is free and unmetered**, it
allows **direct file downloads** (unlike Google Drive / Dropbox, which throttle
them), and it is a **different provider** from GitHub, so it actually helps when
GitHub itself is degraded.

---

## How the mirror is designed (the important bit)

Every GitHub link already looks like:

```
https://github.com/chetandivu1234-byte/studysphere-books/releases/download/<tag>/<sha1>.pdf
```

The sync script uploads each file to R2 under the **same `<tag>/<sha1>.pdf`
key**, so a mirror URL is a **pure base-swap**:

```
GitHub : https://github.com/chetandivu1234-byte/studysphere-books/releases/download/  + <tag>/<sha1>.pdf
R2     : https://<your-r2-public-base>/                                                + <tag>/<sha1>.pdf
```

That means the app's fallback is trivial — swap the prefix, keep the tail. The
script also writes `books_online/r2_links.json` (library path → mirror URL) if
you'd rather map explicitly.

---

## One-time setup (your steps — needs your Cloudflare login)

> Heads-up: activating R2 requires adding a **payment method** to your Cloudflare
> account, even for free-tier use. You won't be charged within the free limits
> except the tiny overage below (~2¢/month). That card requirement is the one
> unavoidable signup step.

1. **Create / log in to Cloudflare** at <https://dash.cloudflare.com> (free).
2. **Enable R2** (left sidebar → **R2**) and add a payment method when prompted.
3. **Create a bucket** → name it `studysphere-books` (any name; it just has to
   match `R2_BUCKET` below). Location: Automatic.
4. **Make it publicly readable** so the app can download:
   - Open the bucket → **Settings** → **Public access**.
   - Enable the **r2.dev public development URL**, or (better for production)
     **Connect a custom domain** you own in Cloudflare.
   - Copy the public base, e.g. `https://pub-xxxxxxxxxxxx.r2.dev`. This is
     `R2_PUBLIC_BASE`.
     *(r2.dev is rate-limited and meant for dev/testing; a custom domain is
     unmetered and recommended once you're happy it works.)*
5. **Create an API token** → R2 → **Manage R2 API Tokens** → **Create API Token**
   → permission **Object Read & Write**, scoped to this bucket. Copy:
   - **Access Key ID** → `R2_ACCESS_KEY_ID`
   - **Secret Access Key** → `R2_SECRET_ACCESS_KEY` (shown once)
   - Your **Account ID** (R2 overview page) → `R2_ACCOUNT_ID`

Keep the secret safe. You'll paste these into your terminal as environment
variables — the script reads them from there and never stores or prints them.

---

## Run the sync

In PowerShell, from the repo root `C:\Users\Admin\Downloads\StudySphere`:

```powershell
pip install boto3
```

Set the five variables (this terminal session only — they vanish when you close
it, which is good hygiene for secrets):

```powershell
$env:R2_ACCOUNT_ID        = "your-account-id"
$env:R2_ACCESS_KEY_ID     = "your-access-key-id"
$env:R2_SECRET_ACCESS_KEY = "your-secret-access-key"
$env:R2_BUCKET            = "studysphere-books"
$env:R2_PUBLIC_BASE       = "https://pub-xxxxxxxxxxxx.r2.dev"
```

Preview first (uploads nothing):

```powershell
python tools/r2_mirror/r2_sync.py --dry-run
```

Then the real upload (~11 GB — time depends on your upload speed; it's
**resumable**, so you can stop and re-run, and it skips files already there):

```powershell
python tools/r2_mirror/r2_sync.py
```

When it finishes it will have written `books_online/r2_links.json`.

---

## Wire the fallback into the app

This is the only part that touches the app's download code. Since it's a
base-swap, the logic is small. Pseudocode for the download layer:

```
GITHUB_BASE = "https://github.com/chetandivu1234-byte/studysphere-books/releases/download/"
R2_BASE     = "https://pub-xxxxxxxxxxxx.r2.dev/"

def download(url):
    try:
        return fetch(url, timeout=10)              # primary: GitHub
    except (Timeout, HTTPError in {429, 5xx}, ConnError):
        if url.startswith(GITHUB_BASE):
            mirror = R2_BASE + url[len(GITHUB_BASE):]   # same <tag>/<sha1>.pdf
            return fetch(mirror, timeout=20)       # fallback: R2
        raise
```

Notes:
- No catalog change is required if you derive the mirror by base-swap at
  download time. (Alternatively, carry both URLs using `r2_links.json`.)
- **Where this goes:** today the download layer is in
  `StudySphere_test_build/app.py`, currently owned by the Flutter-rewrite work.
  The cleanest home for this is the **Flutter app's networking layer** — build
  the primary+fallback there rather than bolting it onto the Kivy app.

---

## Keeping it in sync

Re-run `r2_sync.py` whenever content changes (it only uploads new/changed
files).

**Automatic sync:** `tools/github_upload.py` now mirrors to R2 for you at the end
of its run — but only when the `R2_*` env vars (at least `R2_BUCKET`) are set in
that same shell. If they aren't, it skips R2 silently and behaves exactly as
before. The mirror is best-effort: if an R2 upload fails, the GitHub upload still
succeeds and you just re-run `r2_sync.py` to catch up. It syncs the same library
folder the uploader used (`--library` is passed through), so GitHub and R2 always
serve byte-identical files.

---

## Cost (be clear-eyed)

- **Storage:** free up to 10 GB-month; you're at ~11 GB → ~1 GB over →
  **about 2¢/month** ($0.015 per GB-month).
- **Downloads (egress):** **free and unmetered** on R2.
- **Operations:** 10 million reads/month free; well above your scale.
- A payment method on file is required to activate R2 (see setup step 2).

So: a couple of cents a month for a real, independent download fallback.
