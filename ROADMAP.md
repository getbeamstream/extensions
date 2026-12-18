# Extension roadmap

Extensions we would like in the store. Each one fits what extensions can do today (read what is
typed, show rows, open, copy, paste, run a command again) with tools that come with macOS or
Homebrew, and no API key. Want to write one? Say so in an issue, then follow
[Add your extension](README.md#add-your-extension).

## For developers

- **Recent Projects**: the git repositories in your code folders, most recently changed first;
  ↩ opens one in your editor (VS Code, Cursor, Zed…), ⌘↩ in the terminal.
- **Kill Port**: `port 3000` shows what listens on that port (`lsof -i`); ↩ stops it.
- **Encode and Decode**: Base64, URL encoding, a decoded JWT, SHA and MD5 hashes of what you type;
  ↩ copies.
- **Timestamps**: `ts 1734441600` as a readable date in your time zone and in UTC; `ts now` as a
  Unix timestamp.
- **Colors**: `#ff5f57` as RGB, HSL, SwiftUI and CSS, with the closest emoji square as its icon.
- **Fake Data**: lorem ipsum, names, e-mail addresses and UUIDs, pasted in place.

## For the Mac

- **Apple Music**: play, pause, skip and set the volume, like the Spotify extension.
- **Timer**: `timer 10` ends with a notification; a background process does the waiting, as in
  the Pomodoro extension.
- **Reminders and Notes**: `remind buy bread` adds a reminder, `note …` a note, through the apps'
  scripting.
- **Keep Awake**: stop the Mac from sleeping for a while (`caffeinate`).
- **Wi-Fi and Bluetooth**: turn them on and off, connect your headphones (`blueutil` from Homebrew).
- **Focus and Do Not Disturb**: switch them in one key.
- **Dictionary**: definitions from the dictionary built into macOS, offline.

## On the web, without a key

- **Weather**: `weather paris` from wttr.in.
- **Crypto and Stocks**: prices from public APIs.

## Done

- [Spotify](https://github.com/getbeamstream/beamstream-spotify)
- [Docker](https://github.com/getbeamstream/beamstream-docker)
- [GitHub](https://github.com/getbeamstream/beamstream-github)
- [Homebrew](https://github.com/getbeamstream/beamstream-brew)
- [Pomodoro](https://github.com/getbeamstream/beamstream-pomodoro)
