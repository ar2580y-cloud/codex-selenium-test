# Operational Notes

- Manual login is mandatory; the automation pauses for human confirmation before proceeding.
- Keep credentials outside of version control. Use `.env` files with secure storage.
- Log files rotate automatically. Archive logs in a secure location for auditing.
- Known risk: Selenium selectors may break if Office Station updates the UI.
