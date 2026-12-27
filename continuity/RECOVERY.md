# Keeping The Open Treasury alive: recovery runbook

Written for anyone (person or AI) who has to move or rebuild the show. Rights vary by episode: read each episode's page and source notes before reusing. Never add passwords, private notes or unreleased material to this repository.

## What is here
- `manifest.json`: every episode's file name, GUID, size, SHA-256 and current download address.
- `fetch.py`: downloads all the audio, or takes it from a backup folder, and checks every file.
- `move.py`: points the whole feed at a new audio host without changing any GUID.
- `../feed.xml`: the public feed. Keep a copy with any audio backup.

## Where things live (27 December 2026)
- Feed that podcast apps use: https://gigachadmma69.github.io/open-treasury/feed.xml
- Audio: most episodes on the Internet Archive, the rest in this GitHub repository (see manifest).
- Repository snapshot: Software Heritage (search for this repository's GitHub address). Do not count on it for audio.
- An older feed copy, not currently up to date: https://archive.org/download/open-treasury-podcast-feed/feed.xml
- The maintainers hold a private full copy of the public audio.
- How episodes are made: https://github.com/gigachadmma69/open-treasury-how-it-works

## If the Internet Archive is gone
1. `python3 fetch.py audio --from BACKUP_FOLDER`
2. Upload `audio/` to any host that serves MP3 files over HTTPS with byte-range requests.
3. `python3 move.py ../feed.xml https://NEW-HOST/audio/ > feed.new.xml`
4. Check a few episodes play, then replace `feed.xml`.

## If GitHub is gone
1. Get the audio as above (files that were only on GitHub come from the backup folder).
2. Put the audio and the repointed `feed.xml` on the new host.
3. Podcast apps still look at the old GitHub address. The new feed address has to be entered by hand in Apple Podcasts Connect, Spotify for Creators, YouTube and Podcast Index, and announced to listeners. Owning a domain name for the feed would remove this step next time.
4. Episode web pages and cover art are in the repository; a clone or backup of it is needed to restore them.

## Adding episodes without the usual operator
A new episode needs an MP3 on any host and one `<item>` at the top of `feed.xml` with a new, permanent GUID. See FEED_UPKEEP.md in the how-it-works repository. Then add it to `manifest.json` with its size and SHA-256.

## Known gaps
- No custom domain yet, so the feed address is tied to GitHub.
- `move.py` moves audio only; episode web pages and artwork links still point at the old site.
- The manifest is a snapshot; regenerate it after new episodes.
