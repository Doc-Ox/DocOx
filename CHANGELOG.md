# Changelog

All notable changes to DocOx are listed here. The newest version is at the top.

---

## v0.4.0-beta.4+build.20261204

### Added
- English and Bahasa Indonesia languages. Click the flag at the bottom right of any screen to switch:
  - 🇬🇧 English
  - 🇮🇩 Bahasa Indonesia
- All menus, buttons, messages, previews, and the About page are translated.

### Changed
- Preview options and switches stay in the same state when the language changes.
- The title list on the welcome screen keeps your choice when you switch languages.

## v0.4.0-beta.3+build.20261204

### Added
- Light and dark mode switch on the welcome screen, in the top-right corner.

### Changed
- Preview highlights now use soft colors that match the theme:
  - Show spaces: green
  - Show unique code: orange
  - Show non-keyboard: pink
- Light and dark versions of each highlight are tuned so the text stays easy to read.
- Title and Specify choices are kept when switching theme.

## v0.4.0-beta.2+build.20261204

### Fixed
- The OK button did not appear and could not be clicked, so the welcome form could not be used. Fixed a name conflict inside the rounded button code.
- The welcome screen was pinned to fixed pixel positions, so it looked off-center when the window was maximized. The logo, welcome text, and form now center themselves in the window.
- The Enter key now submits the name from the welcome form.

### Changed
- Version bumped to `v0.4.0-beta.2`.

## v0.4.0-beta.1+build.20261204

### Added
- Top navigation bar with **File** (Home, Check Update, Exit) and **Help** (About DocOx, GitHub).
- Light and dark mode switch with a sun and moon toggle, placed next to the Help menu.
- **Home** returns to the welcome screen with a fade transition.
- **Check Update** opens the GitHub Releases page in your browser.
- **GitHub** opens the DocOx GitHub page in your browser.
- Preview options are now switches that can be turned on together, so you can see metadata, spaces, non-keyboard characters, and unique codes at the same time.
- Rounded buttons.
- Version and "Made with love" shown in the footer.
- Documentation: `HOW_TO_USE.md` and this `CHANGELOG.md`.

### Changed
- Welcome screen text is now "Welcome Families!".
- Version text is smaller and sits at the bottom right. The status text sits at the bottom left, with the same baseline.
- Colors are based on `#99AFD7`. The light theme is a soft tint of that color, and the dark theme is a deeper, soft version of it.
- The window can be resized, and the layout adapts to the window size.
- Font changed to a rounder, slightly bolder style when available (Nunito, if installed; otherwise Segoe UI).
- Icon files moved to the `icon` folder.

### Fixed
- The title bar showed a default feather icon. It now shows the DocOx logo.
- The small logo in the top-left corner has a cleaner edge with no dark outline.
- Preview highlights no longer disappear when the window is resized.

---

## v0.3.0-beta.1+build.20261204

### Added
- Intro screen with a bouncing logo and a name and title form (Mr., Mrs., Specify, None).
- Preview highlights for spaces, non-keyboard characters, and unique codes.
- Two fix modes: **Fix ONLY invisible characters** and **Fix ALL unicode characters**.
- Logo bundled inside the exe.
- Support for Office files (docx, xlsx, pptx), OpenDocument files, PDF, and plain text.

### Notes
- First public beta build.
- Invisible characters are not removed from PDF files.
