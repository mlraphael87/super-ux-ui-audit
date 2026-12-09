# Localisation and RTL

Use this for multilingual products, products sold across regions, and right-to-left languages (Arabic, Hebrew, Persian, Urdu).

## Localisation readiness (visible in screenshots)
- **Text expansion:** German/Finnish/French can run 30–40% longer than English, and short labels can double. Check fixed-width buttons, tabs, table headers and nav for truncation risk.
- **Concatenated strings:** UI that builds sentences from pieces ("You have" + n + "items") breaks grammar in other languages. Look for odd plurals and gender.
- **Plurals and counters:** "1 items" / "(s)" hacks. Many languages have several plural forms (Arabic has six), so count strings must use proper plural rules.
- **Text in images:** can't be translated.
- **Formats:** dates, numbers (1,000.50 vs. 1.000,50), currency position, names (single name field vs. first/last), addresses (not every country has states/postcodes), phone numbers.
- **Icons and colours** with cultural meaning (thumbs-up, owl, red/green for gains in some East Asian markets is reversed).
- **Fonts** supporting the scripts needed (CJK, Arabic, Devanagari, Bangla) with proper line heights.
- **Language switcher** findable, showing language names in their own language ("العربية", not "Arabic").

## RTL checks
- **Mirroring:** the whole layout flips — navigation, sidebars, progress direction, back/forward arrows, breadcrumbs, carousels, sliders, alignment of text and form labels.
- **Do not mirror:** logos, media playback controls (play stays pointing right), clocks, checkmarks, most numerals and phone numbers, code, graphs' time axis (usually), brand images.
- **Directional icons** (arrows, "send", "reply", undo/redo) mirrored correctly; non-directional icons unchanged.
- **Bidirectional text:** mixed Arabic + English/numbers render in the correct order; emails/URLs/IDs stay LTR inside RTL text.
- **Text alignment** follows reading direction (start-aligned), not hard-left.
- **Typography:** Arabic often needs larger size and more line height than Latin for equal legibility; avoid letter-spacing on Arabic (breaks joined script); avoid italics/ALL CAPS reliance.
- **Forms:** labels and inputs right-aligned; numeric inputs may stay LTR.
- **Charts and tables:** column order mirrors; check whether the time axis should run right-to-left for the audience.
- **Mixed-direction UIs** (RTL app with LTR user content) handled per field.
- **Mobile RTL:** the back-swipe edge and back arrows mirror; swipe actions on list rows mirror (the "delete" side flips); tab order runs right to left; progress and onboarding carousels advance in the reading direction.

## Severity
- Untranslated critical content or broken layout in a supported locale → 3–4
- Partial mirroring/inconsistent icons → 2
- Minor format inconsistency → 1–2
