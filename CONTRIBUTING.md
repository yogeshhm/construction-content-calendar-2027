# Contributing

Thank you for helping make the **2027 Construction Lead-Gen Content Calendar** better for builders, contractors, architects, and civil engineers everywhere!

## Ways to Contribute

1. **Add regional festivals or local construction expos** (e.g., Bihu, Pongal sub-days, Gudi Padwa local variants, regional trade shows).
2. **Fix a date discrepancy** (e.g., confirmed moon-sighting updates for Islamic festivals like Eid-ul-Fitr, Eid-ul-Adha, Muharram, or Milad-un-Nabi).
3. **Share high-converting caption templates or lead-gen hooks** in `templates/caption-templates.md`.
4. **Translate hooks/templates** into regional languages (Kannada, Hindi, Tamil, Telugu, Marathi, Malayalam, etc.).

## How to Submit Changes

1. Fork this repository and create a new branch:
   ```bash
   git checkout -b add-regional-festival
   ```
2. Edit the source data in `scripts/generate_outputs.py` (do **not** hand-edit generated `.csv`, `.json`, or `.ics` files directly).
3. Regenerate all outputs and verify dates:
   ```bash
   python3 scripts/generate_outputs.py
   ```
4. Check that `README.md`, `data/calendar-2027.csv`, `data/calendar-2027.json`, `calendar/construction-calendar-2027.ics`, and `docs/data.js` update cleanly with no errors.
5. Open a Pull Request describing your additions and include a reliable source link for any festival date changes.

## Date Guidelines

- Use ISO format `YYYY-MM-DD`.
- Mark moon-sighting dependent dates with `(Tentative - moon sighting)` in the `notes` field.
- Note Indian panchang variations where North and South India differ (for example, Makar Sankranti, Ayudha Puja, or Hanuman Jayanti).
