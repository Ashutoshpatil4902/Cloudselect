# Standalone ZIP build and local installation

Package the exact approved release commit after review and version approval. Use
Git to package the tracked source, templates, catalog, pricing snapshots, tests,
handover documents and offline academic evidence. The ZIP is a source
distribution and needs Python and dependencies on the destination machine.
The Git repository retains commit history. [Release checklist](RELEASE_V2.0.0.md)

## Build and verify the source ZIP

From a repository checkout with the approved commit available, replace the
example value with the reviewed full SHA.

```sh
release_sha='<approved full commit SHA>'
git rev-parse --verify "${release_sha}^{commit}"
git archive --format=zip --prefix=CloudSelect-v2.0.0/ \
  --output=CloudSelect-v2.0.0.zip "$release_sha"
shasum -a 256 CloudSelect-v2.0.0.zip > CloudSelect-v2.0.0.zip.sha256
unzip -t CloudSelect-v2.0.0.zip
```

Record the exact SHA, archived snapshot versions, tested operating systems and
Python versions with the checksum. On Linux, `sha256sum` can replace `shasum`.
On Windows, use `Get-FileHash CloudSelect-v2.0.0.zip -Algorithm SHA256` in
PowerShell and compare the reported hex digest. Extract and test a clean copy
before distributing it. The archive excludes the `.git` database, untracked
files, machines' virtual environments and private local configuration.

## Install from the extracted folder

Use Python 3.12. The frozen development baseline also passed tests on Python
3.9.6. Open a shell in the extracted `CloudSelect-v2.0.0` folder. Separate
commands below are supplied for macOS/Linux and for Windows PowerShell.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python -m pytest -q
FLASK_DEBUG=0 HOST=127.0.0.1 PORT=5088 python app.py
```

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
$env:FLASK_DEBUG='0'
$env:HOST='127.0.0.1'
$env:PORT='5088'
.\.venv\Scripts\python.exe app.py
```

Open [the local app](http://127.0.0.1:5088) and verify scenario D and its JSON
download. Stop the server with Ctrl+C. Port 5088 can be replaced with another
unused local port. No cloud account, database or API credentials are required.

## Offline use

Install dependencies in advance. For a disconnected presentation computer,
download a wheelhouse on a connected machine using matching OS, architecture
and Python before transferring it. Keep the wheelhouse separate from the source
ZIP and verify installation without network access.

```sh
python -m pip download --only-binary=:all: -r requirements.txt -d wheelhouse
python -m pip install --no-index --find-links=wheelhouse -r requirements.txt
```

The decision engine loads its evidence locally. The UI can request Google Fonts
when online and uses fallback fonts without that connection. The saved JSON,
CSV and SVG evidence can be viewed without a server. Replay of a downloaded
record from the matching ZIP revision works locally. Replaying a historical
export against the exact earlier reviewed source requires access to the
corresponding Git objects, so keep an approved local repository clone for that
exercise. Figure regeneration uses the optional report environment.

[Examination runbook](PHASE_08_DEMO.md) · [Offline evidence directory](evidence/phase8/) · [Academic handoff](PHASE_09_SUBMISSION.md)
