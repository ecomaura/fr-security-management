# F&R Security Management Pvt. Ltd. website

Static multi-page site (HTML/CSS/JS), built with `python3 build.py`.

## Before going live
Edit the settings at the top of `assets/site.js`:
- `whatsapp`: WhatsApp number in international format (digits only)
- `formEndpoint`: your Formspree (or similar) form URL so the inquiry and careers forms send email
- `phone`, `email`

Also replace `[Office address]`, business hours and the Google Maps embed in `build.py`, then run `python3 build.py`.
If you use a custom domain, update `BASE` in `build.py`.
Privacy Policy and Terms pages are draft templates that need company review.
