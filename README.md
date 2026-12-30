# Catppuccin Blood

An independent dark variant inspired by [Catppuccin Mocha][palette]
and [Blood][blood]. The berry accent (`#e47a9a`) sits between the
plum shadows and the warmer diagnostic red. It has 5.94:1 contrast
against Base (`#221c2c`).

![Blood palette and syntax study](assets/preview.svg)

## Usage

Choose a native file from [ports](ports/). Examples:

- **OpenCode v2:** copy the JSON into `~/.config/opencode/themes/`.
  Select `catppuccin-blood` under Open settings → Theme. The light
  mode uses OpenCode's Catppuccin light palette.
- **Pi:** copy the JSON into `~/.pi/agent/themes/` and select
  `catppuccin-blood` in settings.
- **Rex:** the JSON is a custom theme record for the macOS settings
  hook. Its `id` is the dark theme ID. Keep other theme records.
- **Ghostty:** copy the `.conf` into `~/.config/ghostty/themes/`
  and set `theme = catppuccin-blood.conf`.
- **Zed:** copy the JSON into `~/.config/zed/themes/` and select
  `Catppuccin Blood`.
- **VS Code:** copy the entire `ports/vscode` folder into
  `~/.vscode/extensions/darvid.catppuccin-blood-0.1.0`.
- **Starship, Windows Terminal and Spicetify:** merge the palette,
  scheme or color section into the existing configuration.

## Palette and ports

[palette.json](palette.json) keeps the 26 standard roles separate
from the Blood accent. This is a community variant, not an official
fifth flavor. See the [specification][spec] and [style guide][style].

Edit the palette or `templates/`, then run:

```sh
python3 generate.py
python3 generate.py --check
```

Templates use `@base@` for a hex color, `@base:hex@` to omit the
hash, and `@base:red@` (or green or blue) for normalized channels.
The VS Code extension manifest is static.

## Credits

Based on Catppuccin, [OpenCode's v2.5.1 theme][oc], and the
[Claude Code port][cc]. See [LICENSE](LICENSE).

[palette]: https://catppuccin.com/palette/
[blood]: https://github.com/anomalyco/blood
[spec]: https://github.com/catppuccin/catppuccin/blob/main/docs/specs.md
[style]: https://github.com/catppuccin/catppuccin/blob/main/docs/style-guide.md
[oc]: https://github.com/anomalyco/opencode/tree/v2.5.1/packages/cli-rs/crates/ui/src/theme/generated
[cc]: https://github.com/vishwajitsarnobat/catppuccin-claude-code
