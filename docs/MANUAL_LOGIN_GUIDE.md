# Manual Login Guide

This document explains how to pause the automation to allow a human to complete the login sequence safely before Selenium continues with automated tasks.

1. Launch the automation using `python -m office_station_automation`.
2. The script will open the Office Station login page and display a prompt in the terminal.
3. Complete the login flow manually (including multi-factor authentication).
4. Once you reach the dashboard, return to the terminal and press Enter so the automation resumes.
5. Observe the browser as the automation completes the remaining workflow until the confirmation screen is displayed.

Always verify the final confirmation page before submitting the request.
