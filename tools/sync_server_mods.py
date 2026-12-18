"""Make a local server mods folder match this pack (mods whose side is "server" or "both").

Downloads missing jars (checked against the pack's sha512), deletes jars the pack
no longer lists, then with --upload mirrors the folder to the server's mods
folder with rclone (--size-only: jar names carry their versions). Restart the
server afterwards.

The mods folder defaults to ../MinecraftServer/create_21_1/server/mods next to
this repo if it exists, else server-mods/ in this repo (ignored by git and packwiz).
The rclone remote (default nitroserv:Minecraft/mods) must be set up on this
computer: its login never goes in a repo.

Usage: python tools/sync_server_mods.py [--upload] [--mods-dir DIR] [--remote REMOTE]
"""
import argparse
import glob
import hashlib
import os
import re
import subprocess
import sys
import urllib.request

PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIBLING_MODS = os.path.join(PACK, "..", "MinecraftServer", "create_21_1", "server", "mods")
LOCAL_MODS = os.path.join(PACK, "server-mods")
REMOTE = "nitroserv:Minecraft/mods"


def field(text, key):
    m = re.search(rf'^{key}\s*=\s*"([^"]*)"', text, re.M)
    return m and m.group(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--upload", action="store_true", help="also rclone sync the folder to the server")
    ap.add_argument("--mods-dir", default=SIBLING_MODS if os.path.isdir(SIBLING_MODS) else LOCAL_MODS)
    ap.add_argument("--remote", default=REMOTE)
    args = ap.parse_args()
    mods_dir = os.path.normpath(args.mods_dir)

    wanted = {}
    for f in sorted(glob.glob(os.path.join(PACK, "mods", "*.pw.toml"))):
        t = open(f, encoding="utf-8").read()
        if field(t, "side") in ("server", "both"):
            wanted[field(t, "filename")] = (field(t, "url"), field(t, "hash"))
    if not wanted:
        sys.exit(f"No server mods found in {PACK}")

    os.makedirs(mods_dir, exist_ok=True)
    for name in sorted(os.listdir(mods_dir)):
        if name.endswith(".jar") and name not in wanted:
            os.remove(os.path.join(mods_dir, name))
            print(f"  removed  {name}")
    for name, (url, sha512) in wanted.items():
        path = os.path.join(mods_dir, name)
        if os.path.exists(path) and hashlib.sha512(open(path, "rb").read()).hexdigest() == sha512:
            continue
        req = urllib.request.Request(url, headers={"User-Agent": "create-server-pack-sync"})
        data = urllib.request.urlopen(req).read()
        if hashlib.sha512(data).hexdigest() != sha512:
            sys.exit(f"Hash mismatch for {name}, nothing more changed")
        open(path, "wb").write(data)
        print(f"  added    {name}")
    print(f"{mods_dir}: {len(wanted)} jars, matches the pack")

    if args.upload:
        subprocess.run(["rclone", "sync", mods_dir, args.remote, "--size-only", "-v"], check=True)
        print("Uploaded. Restart the server to load the new mods.")


if __name__ == "__main__":
    main()
