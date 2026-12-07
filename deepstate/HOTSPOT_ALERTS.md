# Daily Ukrainian hotspot alerts

## Public map on GitHub Pages

`.github/workflows/deepstate-map.yml` reuses this checker and its geometry
ledger; it does not rerun or alter the notebook. The notebook and
`hotspot_selector.py` are unchanged. The workflow runs daily at 06:30 UTC and
supports **Run workflow**. Normal runs now execute `download_deepstate.py`
first, store/verify the source snapshot in MongoDB, and only then analyze it.
The same existing Actions secrets cover the entire pipeline; no server or cron
job is required. After a successful full Actions run, remove the old server's
`deepstate_download.sh` cron entry to avoid running two downloaders.

The downloader retains the existing epoch-inclusive `doc_hash` format and
requires the existing unique hash index. Duplicate inserts on reruns are
successful no-ops. HTTP errors, malformed/empty responses, nonduplicate write
errors and incomplete storage fail the run before analysis, Pages or Telegram.
Logs omit raw driver errors and credential-bearing connection strings.
Publication-only replays (`publish_recorded_change`) skip downloading and use
the previously stored snapshot history.

A qualifying *unreported* change follows this order:

1. `check_hotspot.py --prepare-map _site/deepstate` generates a standalone
   Leaflet page from the selected area, unchanged selector measurements, and
   the stored baseline/latest polygons. It embeds only geometry, public source
   labels, dates, and measurements. It also writes a private pending record
   outside `_site`; this record is never uploaded.
2. Actions configures Pages, uploads only `_site`, and waits for successful
   `deploy-pages` completion. Generation/deployment failures cannot send an
   alert or acknowledge the detected gain.
3. `check_hotspot.py --notify-published <public-url>` uses the existing Telegram
   delivery function, adds the public map link, and acknowledges the same full
   comparison geometry as the original checker.

No gain above `MIN_GAIN_KM2`, or no qualifying unreported gain, exits **zero**,
does not upload/deploy a map and does not contact Telegram. The previous map
remains public. Internal state pruning on no-gain checks is preserved.
The first public page is created only after the first qualifying unreported
change; previously acknowledged gains are not republished just to seed Pages.

An explicit publication-only exception is available for initial previews:
**Run workflow → publish_recorded_change**. This renders the most recent
acknowledged alert's saved area, original measurements and comparison dates,
using only history up to its recorded snapshot epoch. It never reruns detection,
sends Telegram, writes pending notifications or changes the ledger. Normal
scheduled/manual runs keep the existing new-change gate. The matching CLI is
`check_hotspot.py --publish-last-recorded _site/deepstate`.
The site root links/redirects to `deepstate/`, including under a custom domain.
The canonical public map is <https://walkerrowe.com/deepstate/>. Future normal
qualifying runs deploy to that same Pages site, then append its confirmed
deployment URL to Telegram. No-change runs keep the existing page and send nothing.

For a live credential/permission check without posting, use **Run workflow →
verify_telegram** (or `check_hotspot.py --verify-telegram`). This only calls
Telegram's read-only `getMe` and `getChatMember` endpoints. It can be combined
with `publish_recorded_change` to refresh page content without an alert or
ledger update. Scheduled runs leave both manual options off.

Public URL (after the first successful qualifying deployment):

<https://werowe.github.io/hypatia_lab/deepstate/>

The page provides drag-to-pan, mouse-wheel zoom, +/− controls, a return-to-area
button, baseline/latest layer selection, the yellow analysis boundary, all
reported measurements and the notebook's source attribution/uncertainty
notes. It embeds the comparison snapshots instead of fetching a possibly
newer live map, so its polygons agree with the reported dates. Leaflet 1.9.4
and OpenStreetMap tiles need internet access; no Google Maps key is used.

### One-time configuration and state handoff

Do this handoff before enabling the workflow. **Use one notification runner**:
do not leave the cron checker running alongside Actions with a separate local
ledger. The steps below describe the original ledger migration. That migration
is already complete for walker-server. Downloads now run in Actions too, so
the old cron entry can be removed after a verified full Actions run.

1. Set `DEEPSTATE_CHECK_IN_ACTIONS=1` in the server cron environment (for
   example, prefix its existing command with `DEEPSTATE_CHECK_IN_ACTIONS=1`).
   Wait for any already-running checker to finish. With this flag the existing
   wrapper still downloads, then skips its local notification check. Its
   default behavior is unchanged without the flag.
2. Update the server checkout, retaining `.env`, `telegram.env` and especially
   `.hotspot_notification_state.json`. From `deepstate/`, run with the existing
   checker interpreter:

   ```bash
   /home/werowe/venvs/main/bin/python check_hotspot.py --migrate-state-to-mongodb
   ```

   This imports the current ledger into `geodb.hotspot_notifications`, document
   `_id=hotspot-notifications-v2`. It migrates legacy snapshot state using the
   existing migration logic and refuses to overwrite an existing MongoDB
   ledger. It also refuses to initialize from a missing local file: restore the
   server's actual ledger instead of resetting duplicate protection. Back it
   up before handoff. The MongoDB user needs read access to `geodb.geodata` and
   read/write access to `geodb.hotspot_notifications`. Actions fails closed if
   the migrated ledger is absent; no cache or public Git branch stores it.
3. In **Settings → Environments → deepstate → Environment secrets** (the
   environment used by the workflow), or under repository
   **Settings → Secrets and variables → Actions**, configure the
   existing names: `MONGODB_USER`, `MONGODB_PWD`, `CLUSTER`,
   `TELEGRAM_BOT_TOKEN`, and `TELEGRAM_CHAT_ID`.
   `BOT_TOKEN` and `CHANNEL_ID` remain accepted aliases. `TELEGRAM_MESSAGE_ID`
   is optional: configure it only if the existing setup edits a fixed message.
   Leaving it unset preserves the server's current new-post delivery mode.
   The existing geometry ledger suppresses already acknowledged changes.
   Do not copy
   any secret into source files, workflow literals, or generated HTML.
4. Permit Actions runners to connect to MongoDB under your cluster's network
   access policy. GitHub-hosted runners do not have a single fixed outbound IP;
   use a permitted self-hosted runner if fixed egress is required.
5. In **Settings → Pages → Build and deployment → Source**, select **GitHub
   Actions**. Permit the `main` branch in the `deepstate` environment.
   Enable repository Actions if disabled. No personal access token is needed:
   deployment uses the workflow's `GITHUB_TOKEN` and OIDC permissions.
6. With the changes on `main`, run **Actions → DeepState map → Run
   workflow**. A successful no-op is expected if the ledger already covers the
   available gains. Confirm the next qualifying run deploys before notifying.

Actions serializes the whole check/publication/acknowledgement sequence. MongoDB
persists the original geometry ledger across runners. Delivery keeps the
existing retry behavior. An unchanged successful edit, when using a fixed
message ID, is already handled by the existing delivery function.
Do not manually invoke `--notify-published` before a
deployment has succeeded; Actions supplies its confirmed deployment URL.

Regression checks (no live Telegram messages or MongoDB needed):

```bash
python -m unittest -v test_hotspot_notifications test_map_publication test_download_deepstate
```

The legacy server-only operation below remains available as a manual fallback.
Once the full Actions pipeline is enabled, keep its old cron entry removed.

The legacy 05:00 cron entry on walker-server runs `deepstate_download.sh`.
That wrapper downloads first, then skips its local checker when
`DEEPSTATE_CHECK_IN_ACTIONS=1`. Actions now performs both operations itself;
the wrapper is not used by the GitHub workflow.

## Calculation and Telegram message

`hotspot_selector.py` contains the calculation ported from
`time_series_whole_country.ipynb`. Default selection preserves the notebook's
comparison and its original result fields. Settings remain a four-day
lookback, 15 km window, 5 km stride, and 0.01 km² minimum gain.

The monitor additionally excludes previously reported gain geometry when
searching for a window. This lets it find a smaller new hotspot even if an
older, larger gain is still inside the four-day comparison. A notification
requires at least 0.01 km² of unreported gain in the selected window.

Successful notifications create a new post in the configured Telegram channel
unless `TELEGRAM_MESSAGE_ID` selects an existing message to edit.
Each brief message includes:

- Baseline and latest source dates, and the comparison method.
- Total gain in the selected window and the portion newly detected.
- Newly mapped occupied area and occupied-to-gray area in that window.
- The selected area's top-left and bottom-right coordinates (latitude,
  longitude), plus a DeepState map link to its center.

The opposite-direction indicators describe source-map changes; they are not
independently verified battlefield observations or a computed net gain.
Changes to the notebook calculation should also be applied to the standalone
selector, keeping the alert-specific exclusion behavior.

## First-detection tracking

The previous snapshot-date key was replaced by persistent geometry tracking
in `.hotspot_notification_state.json` (version 2, EPSG:3035, mode 0600).

- A gain already reported does not alert again merely because the source
  timestamp, comparison dates, method or selected window changes.
- After a confirmed Telegram delivery, the entire gain footprint observed in
  that comparison is acknowledged. The message describes its largest fresh
  compact hotspot; unchanged secondary hotspots do not generate later alerts.
- Unreported additions below the threshold stay unacknowledged. They can
  accumulate into a qualifying change while present in the rolling comparison.
- Acknowledged land leaving the latest liberated layer is removed from the
  cache, including during a no-gain run. If it is later regained and qualifies
  under the notebook's comparison, it can be reported again.
- An audit ledger stores the notification time, source epoch, selected bounds,
  comparison details and delivered message. It records alerts only after
  Telegram confirms success. Failed sends can be retried.
- State writes are atomic. The existing lock prevents concurrent checks.
  Dry runs neither send messages nor change the tracking state.

An old snapshot-only state file is migrated using the gain geometry from its
saved historical epoch. Unrecognized state is not silently discarded;
unreadable/corrupt state or missing history required for migration causes an
error. Back up the state with the code: deleting it loses duplicate protection
and can cause existing gains to be reported again.

No gain above the threshold, or no qualifying unreported gain, is a normal
silent result. It does not mean every frontline position is unchanged. Other
calculation, database or delivery errors exit nonzero and are recorded in
`deepstate_download.log`.

## Configuration and operation

Private `telegram.env` (mode 0600) defines `TELEGRAM_BOT_TOKEN` and
`TELEGRAM_CHAT_ID`, with optional `TELEGRAM_MESSAGE_ID`. The program also accepts
`BOT_TOKEN` and `CHANNEL_ID` from the environment. Removing the message ID
selects new-message delivery instead of editing. Never put the bot token in
source files. Credentials, runtime state, lock, backups, staging and bytecode
are excluded through this repository's `.git/info/exclude`.

Preview the calculation using current tracking, without sending or saving:

```bash
cd /home/werowe/Documents/hypatia_lab/deepstate
/home/werowe/venvs/main/bin/python check_hotspot.py --dry-run
```

Run normally with conditional notification and persistent tracking:

```bash
cd /home/werowe/Documents/hypatia_lab/deepstate
/home/werowe/venvs/main/bin/python check_hotspot.py
```

Run regression checks with synthetic map changes and mocked Telegram delivery:

```bash
cd /home/werowe/Documents/hypatia_lab/deepstate
/home/werowe/venvs/main/bin/python -m unittest -v test_hotspot_notifications
```

The tests cover metrics and bounds, unchanged gains across advancing dates,
new smaller hotspots, sub-threshold additions, loss and regain, delivery
failure/retry, state migration, dry runs and persisted duplicate protection.
No real test notifications are sent. Previous deployed files are backed up
under `.hotspot_backups/`.
