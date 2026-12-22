# Beamstream extensions

The catalog of [Beamstream](https://github.com/getbeamstream/beamstream)'s Extension Store. Open
Beamstream, type `store`, and press ↩ on an extension to install it; ↩ again updates it, ⌃X moves
it to the Trash, ⌘↩ shows its code on GitHub.

Beamstream reads [`index.json`](index.json) from this repository when the store opens, and installs
an extension by downloading its repository's archive from GitHub into
`~/Library/Application Support/Beamstream/extensions/<id>`. Nothing else is sent anywhere.

Ideas for new extensions are in [ROADMAP.md](ROADMAP.md). Questions about writing one: ask on
[Discord](https://discord.gg/uj86tUC6Dz).

## Add your extension

1. Make your extension: a folder with an `extension.json` and a command in any language, as
   [docs/extensions.md](https://github.com/getbeamstream/beamstream/blob/main/docs/extensions.md)
   describes. Put it in a public GitHub repository, with a README saying what it does and what it
   needs installed.
2. Open a pull request here adding it to `index.json`, keeping the list sorted by name:

```json
{
  "id": "my-extension",
  "name": "My Extension",
  "description": "What it does, in one short sentence",
  "icon": "🧩",
  "author": "your GitHub name",
  "repo": "you/beamstream-my-extension",
  "ref": "the full commit SHA to install"
}
```

| Field         | Meaning |
|---------------|---------|
| `id`          | The folder it is installed in: lowercase letters, digits and `-`. Unique in the catalog. |
| `name`        | Shown in the store, Title Case. |
| `description` | One short sentence, sentence case, no final period. |
| `icon`        | An emoji. |
| `author`      | Your name or GitHub login. |
| `repo`        | `owner/name` of the GitHub repository. |
| `path`        | The extension's folder in the repository, when it is not at its root. |
| `ref`         | The commit to install. **Required** for extensions outside getbeamstream: the code at that commit is what gets reviewed, and an update is a pull request changing it. |

## Review

Extensions run with your permissions and Beamstream's (see
[the extension docs](https://github.com/getbeamstream/beamstream/blob/main/docs/extensions.md#tips)),
so every pull request is read before it is merged: the code at `ref`, what it runs, and where it
connects. An extension that sends data somewhere says so in its README.

## License

The catalog is MIT. Each extension has its own license, in its repository.
