<!-- rumdl-disable MD033 -->
<h1 align="center">
  <img src="assets/logo.svg" alt="Cat in a berry-red drop"><br>
  Catppuccin Blood
</h1>
<!-- rumdl-enable MD033 -->

**Mocha after midnight.** A blackberry dark theme for 18 apps,
inspired by [Catppuccin Mocha][palette] and the [Blood][blood]
programming language.

[![Blood syntax and six palette swatches][preview]][preview]

The signature berry red (`#e47a9a`) marks the active prompt. Errors
get a warmer coral (`#f58a8e`), so a busy terminal doesn't look like
a failed build. Blood on Base (`#221c2c`) has **5.94:1** contrast.

## Pick your port

- **Agents:** [Claude Code](ports/claude/), [OpenCode](ports/opencode/),
  [Pi](ports/pi/)
- **Terminals:** [Ghostty](ports/ghostty/), [Rex](ports/rex/),
  [Warp](ports/warp/), [WezTerm](ports/wezterm/),
  [Windows Terminal](ports/windows-terminal/)
- **Editors:** [Helix](ports/helix/), [VS Code](ports/vscode/),
  [Zed](ports/zed/)
- **Shell:** [Atuin](ports/atuin/), [bat](ports/bat/),
  [Fish](ports/fish/), [Starship](ports/starship/),
  [Television](ports/television/), [Zellij](ports/zellij/)
- **Music:** [Spicetify](ports/spicetify/) for Comfy

## Usage

- **OpenCode v2:** copy the JSON into `~/.config/opencode/themes/`.
  Select `catppuccin-blood` under Open settings → Theme. The light
  mode uses OpenCode's Catppuccin light palette.
- **Pi:** copy the JSON into `~/.pi/agent/themes/` and select
  `catppuccin-blood` in settings.
- **Rex:** use **Import Theme File** with the [Ghostty file][ghostty].
  The Rex JSON is for macOS settings automation.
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

[preview]: assets/preview.svg
[ghostty]: ports/ghostty/catppuccin-blood.conf
[palette]: https://catppuccin.com/palette/
[blood]: https://github.com/anomalyco/blood
[spec]: https://github.com/catppuccin/catppuccin/blob/main/docs/specs.md
[style]: https://github.com/catppuccin/catppuccin/blob/main/docs/style-guide.md
[oc]: https://github.com/anomalyco/opencode/tree/v2.5.1/packages/cli-rs/crates/ui/src/theme/generated
[cc]: https://github.com/vishwajitsarnobat/catppuccin-claude-code
