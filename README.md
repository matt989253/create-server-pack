# Create server pack

Mods and default settings for our Create server (Minecraft 1.21.1, NeoForge 21.1.268),
as a [packwiz](https://packwiz.infra.link/) pack. Clients update themselves from this
repo before every launch.

## Playing (friends)

1. Install [Prism Launcher](https://prismlauncher.org/) and sign in with your Microsoft account.
2. Get `Create 1.21.1 Auto (vX.X.X).zip` from the server's owner (it isn't published here).
3. In Prism: **Add Instance → Import → pick the zip**.
4. Launch it. The first time, a small window downloads every mod; later launches only
   fetch what changed. The server is already in the multiplayer list, the narrator,
   accessibility and tutorial prompts are skipped, and **B** only opens your backpack.

Mods you add yourself in the instance's `mods` folder are left alone. The default
configs shipped here (IPN, Xaero's Minimap radar, Just Zoom, BetterF3, EMI) are only rewritten
when the pack's copy of that file changes.

Already have the old `.mrpack` instance? Import the zip as a new instance, and copy
`options.txt` (and `config/xaero` for your waypoints) across if you want to keep them.

## Maintaining

Needs `packwiz` ([build](https://github.com/packwiz/packwiz) with Go 1.23+:
`go install github.com/packwiz/packwiz@latest`), Python 3, and for server mods
[rclone](https://rclone.org/) with an SFTP remote for the server (`nitroserv:` by default;
its login stays on your computer, never in this repo).

```
packwiz modrinth add <slug>      # add a mod (asks about its dependencies)
packwiz update --all             # update every mod
packwiz remove <slug>
```

1. Set the mod's `side` in `mods/<slug>.pw.toml` (`client`, `server` or `both`), bump
   `version` in `pack.toml`, run `packwiz refresh`, and commit.
2. If a `server` or `both` mod changed: `python tools/sync_server_mods.py --upload`
   downloads the server's mods (checked against the pack's hashes) and mirrors them to
   the server with rclone. Push, then restart the server: clients that updated can't
   join until it runs the same mods.
3. Client-only changes: just push.

`tools/` and `server-mods/` are ignored by packwiz, so they never reach players.

Keep line endings as they are (`.gitattributes` has `* -text`): `index.toml` lists
the hash of every file.
