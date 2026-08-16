# Emergency Sound — iPhone Shortcut

A script-generated iPhone Shortcut for emergencies. When run it:

1. Sets the volume to maximum.
2. Loops 8 times (configurable): flashes the flashlight and speaks
   "Emergency! Emergency! I need help!" out loud at high pitch/volume.
3. Grabs your current location.
4. Opens Messages so you can send that location + an SOS text to a
   contact of your choice.

## Generate the shortcut

```bash
python3 generate_shortcut.py "Emergency Sound.shortcut"
```

Options:

```bash
python3 generate_shortcut.py "Emergency Sound.shortcut" \
    --repeats 12 \
    --message "Help! Call 911!"
```

A pre-built `Emergency Sound.shortcut` is already included in this folder,
so you can skip running the script if the defaults work for you.

## Install it on your iPhone

1. Enable third-party imports once: **Settings → Shortcuts → Advanced →
   Allow Untrusted Shortcuts** (required because this file isn't signed by
   Apple's Shortcuts app — it's totally safe, just not notarized).
2. Get `Emergency Sound.shortcut` onto your iPhone — AirDrop it to
   yourself, email it, or save it into iCloud Drive/Files.
3. Open it from the **Files** app and tap **Add Shortcut** when Shortcuts
   opens it.
4. Open the **Shortcuts** app, find "Emergency Sound", tap the **⋯** menu,
   and edit the **Send Message** step to pick your emergency contact (left
   blank on purpose so you choose it once during setup).

## Trigger it fast

In the shortcut's settings (the **⋯** menu → the "i" icon), turn on:

- **Add to Home Screen** — one tap from your lock screen.
- **Add to Siri** — record a phrase like "Emergency" to trigger it hands-free.
- Or bind it to **Back Tap** (Settings → Accessibility → Touch → Back Tap →
  Double/Triple Tap → Shortcuts → Emergency Sound).

## Customize

Re-run `generate_shortcut.py` with different `--repeats`/`--message`
values, or edit the actions directly in the Shortcuts app after import —
e.g. swap the spoken alert for a specific alarm audio file using the
"Play Sound" action if you'd rather play a recording than use
text-to-speech.
