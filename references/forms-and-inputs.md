# Forms and inputs

Forms are where intent turns into data, and where most abandonment happens. Audit every form on the key tasks.

## Structure
- **Ask less.** For each field: is it needed now, or can it be inferred, defaulted, fetched (e.g. company data from a domain, address autocomplete) or asked later? Unnecessary fields are the #1 form finding.
- **One column** for most forms; multi-column only for tightly related short fields (city / postcode).
- **Logical grouping** with headings; long forms split into steps only when steps are meaningful (and progress is shown).
- **Field order** matches the user's mental order (and paper documents they copy from).

## Labels and help
- Visible labels above fields; never placeholder-only (disappears on typing, low contrast, accessibility failure).
- Optional vs. required marked consistently (mark the minority).
- Format hints shown before input, not only in the error ("DD/MM/YYYY").
- Help text for fields that are ambiguous or have consequences ("This name is visible to your customers").

## Input types and controls
- Right control for the data: date picker *and* typing for dates; segmented control or radio for 2–5 options; select or combobox for many; toggles only for instant-effect settings.
- Correct mobile keyboards (email, number, tel) — verify on live build.
- Autocomplete attributes for name, email, address, payment (WCAG 1.3.5 for personal data).
- Accept flexible formats (Postel's law): spaces in phone/card numbers, pasted values, case-insensitive codes.
- Password fields: show/hide toggle, allow paste and password managers, show rules upfront.
- International users: address forms that adapt to the country (not every country has states or postcodes; field order differs); one "full name" field where splitting isn't needed (people often type their full name into "First name" anyway); phone fields with a country picker and flexible formats; non-Latin characters accepted in names.

## Validation and errors
- Inline validation *after* the user leaves a field (not while typing the first character).
- Errors next to the field, in text, with how to fix it; summary at top for long forms with links to fields.
- Keep all user input after an error.
- Don't disable the submit button without explanation — let users submit and show what's missing, or clearly list what's needed.

## Actions
- Primary button label says the outcome ("Create workspace", "Pay $240").
- Cancel/back don't silently discard; warn on unsaved changes.
- Autosave for long forms and settings, with visible saved state.
- Prevent double submission; show progress on submit.

## Look-for list (quick scan)
- Placeholder-only labels · unclear required fields · CAPTCHA puzzles · asking for the same data twice · phone number required without reason · password rules revealed only after failure · "Submit" labels · reset buttons next to submit · tiny checkboxes · terms checkbox pre-ticked (also a dark pattern) · no saved state on long forms

## Modern / AI alternatives (see the dedicated files)
- Smart defaults and prefill from known context
- "Paste or upload a document and we'll fill this in" (with review before saving)
- Natural-language entry for complex filters or rules ("invoices over $5k from EU customers last quarter")
