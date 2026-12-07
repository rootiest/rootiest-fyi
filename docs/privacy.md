# The privacy notices

The privacy notices for rootiest.com, RootiestID and the services Rootiest Solutions hosts, for the Rootiest Status, Notes, Mail and Icons
apps, the status page and the support desk. They moved here from the `rootiest/privacy` repository; its old addresses
(`pages.rootiest.fyi/privacy/<page>` and `rootiest.com/privacy/<page>`) redirect to the ones below.

## The pages

| File | Published at | Covers |
|---|---|---|
| `content/privacy/index.html` | `https://rootiest.fyi/privacy/` | Lists the notices |
| `content/privacy/services.html` | `https://rootiest.fyi/privacy/services/` | rootiest.com, RootiestID and every hosted service without a notice of its own ([rootiest-infra](https://git.rootiest.dev/rootiest/rootiest-infra) services map). The Terms of Service (`content/pages/terms.html`) link here. |
| `content/privacy/app.html` | `https://rootiest.fyi/privacy/app/` | The Rootiest Status app for Android and Wear OS ([rootiest-status-android](https://git.rootiest.dev/rootiest/rootiest-status-android)). Its Google Play listing's privacy policy field. |
| `content/privacy/notes-app.html` | `https://rootiest.fyi/privacy/notes-app/` | The Rootiest Notes app for Android ([rootiest-notes-android](https://git.rootiest.dev/rootiest/rootiest-notes-android)), a modified Moe Memos. Its Google Play listing's privacy policy field. |
| `content/privacy/mail-app.html` | `https://rootiest.fyi/privacy/mail-app/` | The Rootiest Mail app for Android ([rootiest-mail-android](https://git.rootiest.dev/rootiest/rootiest-mail-android)). Its Google Play listing's privacy policy field. |
| `content/privacy/icons-app.html` | `https://rootiest.fyi/privacy/icons-app/` | The Rootiest Icons app for Android ([rootiest-icons-android](https://git.rootiest.dev/rootiest/rootiest-icons-android)). Its Google Play listing's privacy policy field. |
| `content/privacy/status.html` | `https://rootiest.fyi/privacy/status/` | status.rootiest.dev ([rootiest-hub](https://git.rootiest.dev/rootiest/rootiest-hub), `internal/status`) |
| `content/privacy/support.html` | `https://rootiest.fyi/privacy/support/` | support.rootiest.dev ([rootiest-hub](https://git.rootiest.dev/rootiest/rootiest-hub), `internal/support`) |

Links between notices are relative (`href="../app/"`, `href="../services/#mail"`); the Terms of Service are `href="../../terms/"`.
Each page keeps its own `<p class="updated">Last updated …</p>` line under the title.

## What the notices say, and where each fact comes from

The notices describe what the code does. When any of these change in the source repositories, update the matching page and its
"Last updated" date (on the page and on `index.html`).

| Fact | Source |
|---|---|
| Responsible party: "Chris Laprade, who runs Rootiest Solutions" (footer: the site's "© 2026 Rootiest Solutions" line); contact: the support desk's Privacy & Data Request category (`/new?category=privacy`), or the email form (`/guest`, General Questions) without a RootiestID | Owner's choice, 2026-11-10 |
| Status page: no cookies or analytics signed out; sign-in cookie with name, picture link and groups, 14 days (`STATUS_SESSION_TTL`); sign-in log line with name and groups | rootiest-hub `docs/README.md`, Who sees what; `internal/status/access.go` |
| Status page and support desk: no web access log (Caddy logs only `git.rootiest.dev`); container logs capped at 3 × 10 MB | rootiest-infra `infra-docker-caddy` layout; `docker inspect` on Heracles and Atlas |
| Push addresses: random UnifiedPush topics on our ntfy, forgotten after 30 days without renewal; pushes carry `refresh` or `ticket <id>` only | rootiest-hub `docs/README.md` (app push, Telling the app about replies) |
| Support desk: `users` (sub, name, email, first and last seen), tickets and messages kept until deletion is asked for; internal notes | rootiest-hub `internal/support/store.go` |
| Support desk guests: pending requests 24 h, pruned after 48 h with their IP; log has IP and email domain only; reply links 7 days | rootiest-hub `docs/README.md` (Without a RootiestID); `internal/support/outbox.go` |
| Support desk email: Resend, link only, no message text; outbox kept 30 days after delivery; staff pushes carry the subject only | rootiest-hub `docs/README.md` (Notifications); `internal/support/outbox.go` |
| Support desk session cookie: 8 hours | rootiest-hub `docs/README.md` (Support desk sign-in) |
| Servers: Heracles (Buffalo, New York) and Atlas (Ashburn, Virginia); support desk on Heracles with Atlas as standby | rootiest-hub `config/catalog.json`; rootiest-infra services reference |
| Backups: restic, encrypted on the host, to Backblaze B2 (us-east-005); kept up to 6 months (5 months of snapshots, nightly prune with `--max-unused 0`, hidden files deleted 30 days later); every file locked 30 days after upload (Object Lock, governance mode, since 2026-11-11; no host key can bypass it). Copied weekly (since 2026-11-30) to a second B2 account, `rootiest-backups-copy` in us-west-004, which no host key can reach: same encryption, retention and 30-day lock, hidden files deleted 22 days later | hermes `docs/backup.md` ("The second copy"); `b2 bucket get rootiest-backups`, `rootiest-backups-copy` |
| App: no analytics, ads or crash reporting; permissions INTERNET, POST_NOTIFICATIONS, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS; tokens 14 days (status) and 30 days (support); watch gets the status view only, over the Wearable Data Layer | rootiest-status-android `app/build.gradle.kts`, `AndroidManifest.xml`, `docs/README.md`, `app/.../Watch.kt` |
| Notes app: no analytics, ads or crash reporting; permissions INTERNET, ACCESS_NETWORK_STATE, ACCESS_LOCAL_NETWORK, USE_BIOMETRIC, location (asked only from the note location dialog, one foreground fix, no geocoding); access token sent only to its own host; client certificate kept as a KeyChain alias; remote notes cached on the device and deleted with the account; external Markdown images loaded from their sites; widgets refresh every 30 minutes; About's report link opens the support desk form | rootiest-notes-android `app/src/main/AndroidManifest.xml`, `util/DeviceLocation.kt`, `ui/page/memoinput/MemoLocationDialog.kt`, `data/service/AccountService.kt` (`shouldAttachAccessToken`, `removeAccount`), `data/mtls/MtlsManager.kt`, `ui/component/Markdown.kt`, `widget/WidgetUpdateScheduler.kt`, `src/rootiest/.../AboutItems.kt` |
| Icons app: no analytics, ads, crash reporting or sign-in; permission INTERNET only; fetches index.json and SVGs from icons.rootiest.fyi (User-Agent `rootiest-icons-android`, no access log), and shows Drawn with Math (`icons.rootiest.fyi/svg/`, nothing loaded from elsewhere, other links open in the browser; its builder's drawing in the WebView's local storage, its downloads to Downloads/Rootiest Icons) in a WebView and searches and icons from Iconify (`compose.iconifyHosts`: api.iconify.design, api.simplesvg.com, api.unisvg.com); your own logo and emblem kept in app storage only; Save writes to Downloads/Rootiest Icons through MediaStore, Share through a FileProvider; settings, the icon list and an HTTP cache on the device | rootiest-icons-android `app/src/main/AndroidManifest.xml`, `data/Repo.kt`, `data/Settings.kt` (`OwnStore`), `render/Output.kt`, `ui/ArticleScreen.kt`; icons.rootiest.fyi served by Caddy on Atlas, which logs only `git.rootiest.dev` |
| Services notice: rootiest.com sets no cookies and loads nothing from other companies; only the status badge comes from status.rootiest.dev; no access log | rootiest.com `scripts/check.py`; Caddy logs only `git.rootiest.dev` (rootiest-infra `infra-docker-caddy`) |
| RootiestID: username, name, email, picture, passkey public keys, groups, audit log with IP and browser kept about 90 days; no geolocation database | Pocket ID on Atlas (`docker/pocket-id`, no MaxMind key) |
| Chat: push through Mattermost's push proxy with generic contents; usage reporting off | Mattermost on Prometheus: push contents `generic`, diagnostics disabled by environment override |
| Rootiest AI: OpenAI, Anthropic and Google models; Google web search; debug logging off; log files deleted after 14 days | LibreChat on Hestia (`docker/librechat/.env`: `DEBUG_LOGGING=false` since 2026-11-11); `logs/` pruned daily at 04:53 by `~/docker/librechat/prune-logs.sh` (Hestia crontab), by the date in each file name, because LibreChat's own rotation loses track of its files across restarts |
| Git: registration through RootiestID only; email shown unless kept private (`DEFAULT_KEEP_EMAIL_PRIVATE=false`); request log `/data/access-git.log`, 10 MiB × 30, cookies and auth stripped; mail through Proton SMTP | Gitea on Prometheus; Caddy `git.rootiest.dev` block |
| Short links: anonymous links allowed (`DISALLOW_ANONYMOUS_LINKS=false`); visit stats without IP; mail through Proton | Kutt on Atlas |
| Mail sending: mail between Rootiest addresses stays local; mail that a logged-in user or service sends to outside addresses goes through SMTP2GO (US account: Chicago and Reston), except `rootiest.com` and `rootiest.dev`, which are delivered directly; forwarded copies (Sieve redirects), bounces and reports go out directly; the Bluesky PDS sends as `noreply@rootiest.org` through Stalwart, so its account emails take the relay too; SMTP2GO keeps headers 35 days and, about one message body in 1,000 for 35 days (SMTP2GO privacy policy, Storage of email data). Support will switch the sampling off once the account has sent several hundred messages (reply of 2026-12-07); when it does, remove the sampling from `services.html` and `security.html`; bounces are returned to the sender ("notify sender" on the SMTP user) | Stalwart `x:MtaOutboundStrategy.route` and `x:MtaRoute` `smtp2go` on Prometheus; SMTP2GO privacy policy (Storage of email data) and support's reply; rootiest-infra #316 |
| Coding stats kept forever (`WAKAPI_DATA_RETENTION_MONTHS=-1`) | Wakapi on Atlas |
| Vault: sign-ups off, RootiestID sign-in | Vaultwarden on Atlas |
| Push: login required, deny-all default, cache 168 h, no upstream or Firebase | ntfy on Atlas and Heracles |
| Locations: Atlas (Ashburn, Virginia) with Heracles (Buffalo, New York) as standby; Prometheus (Contabo, St. Louis, Missouri) runs Gitea and Mattermost; Hestia (owned, Massachusetts) runs Immich, LibreChat, SFTPGo and copyparty | rootiest-infra generated `services.md` and `infra-hosts-ssh` hosts reference |
| Backups every 4 to 6 hours per host; kept: last 6, 7 daily, 4 weekly, 5 monthly | hermes `docs/backup.md` |

