# Auto-Assign Whiskers

A pure Blueprint mod for [Whiskerwood](https://store.steampowered.com/app/2489330/Whiskerwood/) that keeps every building staffed with the best-fit Whisker, leaves free hands for construction, sets job priorities from the Daily log and from what your construction sites need, and can send Whiskers to School to retrain.

- **Steam Workshop:** https://steamcommunity.com/sharedfiles/filedetails/?id=3856512467
- Requires the December 11 game update or newer. No UE4SS or other loader.

## Install

Subscribe on the Steam Workshop, **or** download `AutoAssign.zip` from [Releases](../../releases) and unzip it into
`%LOCALAPPDATA%\Whiskerwood\Saved\mods\AutoAssign\`. Don't use both at once.

## Options (Settings > Mods)

| Option | Values | Default |
|---|---|---|
| Auto-Assign Whiskers | Fill + guild swaps / Fill only / Off | Fill + guild swaps |
| Keep Free for Building | 0–20, or any of those "+ Top Up" | 4 |
| Re-educate (beta) | Off / On | Off |
| Daily Log Update | End of night only / End of shift + end of night | End of shift + end of night |
| High Priority | None, Auto (from Daily Log), Food, Materials, ... | None |
| Low Priority | None, Services, Crafted Goods, Fuel, ... | None |

Paused buildings are left alone: use the game's Pause Work button to keep the mod out of a building.
Docks whose ship is out are left alone too, until the ship is back in its berth.

## Logs and bug reports

Activity is written to `%LOCALAPPDATA%\Whiskerwood\Saved\Logs\modlog.txt`, tagged `[AutoAssign]`.
Please include those lines, plus what you expected, in bug reports.

## Building from source

1. Set up the Whiskerwood modkit: https://github.com/Whiskerwood-Modding/Whiskerwood-Project (custom UE 5.8).
   Run its `Automation\update.bat` after every game patch, or the newer ModAPI nodes won't work.
2. In the modkit, create `Content/Mods/AutoAssign/` with two Actor Blueprints: `BP_MapLoad` and `BP_MainMenuLoad`.
3. Run `tools/add_autoassign_vars.py` in the editor (Tools > Execute Python Script) to add BP_MapLoad's variables.
4. Open each Blueprint's Event Graph, select all, delete, and paste the matching file from `blueprints/`.
5. Compile, Save All, then Mod Tools > Cook & Install (copy `AutoAssign.uplugin` into the installed mod folder if it's missing).
6. Load a save: the log should show `[AutoAssign] v1.1.1 ready`.

`workshop/` holds the Workshop description, preview and `workshop_upload.py` (Steamworks UGC through your logged-in Steam client).

## License

MIT, see [LICENSE](LICENSE). Created using the Whiskerwood modkit https://github.com/Whiskerwood-Modding/Whiskerwood-Project.
Whiskerwood is a trademark of its respective owners; this project is not affiliated with them.
