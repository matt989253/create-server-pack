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

Needs `packwiz` ([build](https://github.com/packwiz/packwiz): `go install github.com/packwiz/packwiz@latest`).

```
packwiz modrinth add <slug>      # add a mod (asks about its dependencies)
packwiz update --all             # update every mod
packwiz remove <slug>
```

Then set the mod's `side` in `mods/<slug>.pw.toml` (`client`, `server` or `both`), run
`packwiz refresh`, and commit and push. Server mods (`server` + `both`) are pushed to the
server separately.

Keep line endings as they are (`.gitattributes` has `* -text`): `index.toml` lists
the hash of every file.
