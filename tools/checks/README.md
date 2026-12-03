# Site checks

Browser checks run against a local build. They need Playwright and axe-core:

```
pip install playwright && python -m playwright install chromium
npm install --prefix /tmp axe-core@4
python build.py
python -m http.server 8765 -d _site &      # restart after every build; the build replaces _site
python tools/checks/accessibility.py        # axe audit, light and dark, default and maxed reading settings
python tools/checks/stepper.py              # one-section-at-a-time view, reading settings, focus mode
python tools/checks/save_restore.py         # My progress: save, clear, bad file, restore on a fresh browser
python tools/checks/interactions.py         # quick check, practice, quiz, notes, glossary search
```

Screenshots go to /tmp/ba-shots-*.png. The page lists inside each script name Modules 1 and 2; add new modules as they go live.
