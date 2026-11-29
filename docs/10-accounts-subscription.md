# Accounts, subscription, certificate and supervisor view: design

Version 0.1, 29 Nov 2026. Draft by Claude (Sonnet 5.5). Build plan step 18. Nothing here is a clinical claim. Nothing is built yet: six decisions below are needed first.

## Where things stand

- `dist/app/` is a static, offline-capable course app. Progress is kept only on the learner's own device. There is no login and no server.
- The pilot runs behind a folder password on the web host (`docs/09-hosting-pilot.md`). That is enough for 15 to 20 invited people, not for a paid product.
- The master plan says a small backend enters only at launch, for accounts and payment (`docs/02-master-plan.md`, section 7).

## What launch needs

| Feature | What it does | Who it is for |
|---|---|---|
| Accounts | Sign up, sign in, reset password; one account per person | Every learner |
| Subscription | Pay, renew, cancel; access ends when the subscription ends | Every learner |
| Progress sync | Drill results saved to the account, so a phone and a laptop agree | Every learner |
| Certificate | Issued when the editor's pass rules are met; has a public check page | Learners who finish a tier |
| Supervisor view | A fellowship director sees each fellow's progress and weak views | Fellowship programmes |

## Proposed design

Keep the course itself static, as now: the same `dist/app/` files, built by `tools/build.py`. Add a thin service beside it for only four things: who you are, whether you have paid, your results, and certificates.

```
learner's browser ── static app (dist/app, on the web host)
        │
        └── account service: sign-in, subscription status, results, certificates
                 │
                 └── payment provider (checkout page, renewals, webhook to the service)
```

Why this shape:
- The content pipeline, the ledger and the checks do not change. Content is never stored in the database.
- The offline mode keeps working. Results made offline are sent when the phone is next online.
- The database holds no clinical content and no patient data. It holds names, emails, payment status and drill results.

Course content is not locked down hard by this design. A paying user could copy the files. Real protection of clips (signed, expiring links) can be added later if needed.

## What is stored

| Data | Why | Kept |
|---|---|---|
| Name, email | Sign-in, certificate name | While the account exists |
| Professional details (if decision 4 says so) | Restrict to doctors | While the account exists |
| Subscription status and dates (from the payment provider) | Access control | While the account exists |
| Drill answers: unit, item, right or wrong, date | Progress, spaced repetition, supervisor view | While the account exists |
| Certificates: number, name, tier, date | Public check page | Permanently, unless revoked |

No card numbers are ever stored by us: the payment provider holds them. A privacy notice and terms of use are needed before launch (roadmap, legal items).

## Certificate

- Issued automatically when the rules set by Dr Kunda are met. The build plan names an entry test, unit tests and a final test on unseen clips. The pass mark and the required units are hers to set (decision 5).
- A PDF with the learner's name, the tier, the date, a certificate number, and the editor's name.
- A public page, `/verify/<number>`, shows whether a certificate is real.
- The wording must not claim CME credit, accreditation or a licence to practise unless one is actually obtained.

## Supervisor view

- A director creates a programme and gets an invite code; fellows join with it.
- **Consent:** each fellow agrees to share results with that director, and can withdraw.
- The director sees, per fellow: units done, drill scores by unit, and the views most often answered wrong.
- Directors see results only. They never see payment details.

## Six decisions needed

| # | Decision | Options | Claude's suggestion | Who |
|---|---|---|---|---|
| 1 | Account service | (a) hosted service (for example Supabase or Firebase: sign-in and database ready-made); (b) PHP and MySQL on the existing Hostinger plan; (c) a WordPress membership plugin on a clinic site | (a): least code to secure; the app stays on Hostinger | Pon |
| 2 | Payment provider | An Indian gateway that supports recurring payments and UPI (for example Razorpay or Cashfree); check current fees and features before choosing | One Indian gateway; foreign cards only if needed | Pon |
| 3 | Price and period | Monthly, yearly, or per tier; any fellowship group price | - | Pon |
| 4 | Who may sign up | Anyone; or doctors only, with a medical registration number collected (checked or not) | Collect it; check by hand at first | Pon, Dr Kunda |
| 5 | Certificate rules | Pass mark, required units, final test, wording, signature | - | Dr Kunda |
| 6 | Supervisor access | Fellow's consent per programme (as above), or programme-level agreement | Per-fellow consent | Pon, Dr Kunda |

## Build order, once decided

1. Account service set up; sign-in page; app checks the subscription before opening paid units (the free sample units stay open).
2. Payment: checkout, webhook that sets the subscription, renewal and cancellation, receipt email.
3. Progress sync from the app's existing local records.
4. Certificate generation and the `/verify` page.
5. Supervisor view.
6. Test with made-up accounts and the gateway's test mode; then the pilot group.

Each step is one session of work for Claude. A person must create the accounts with the providers (keys, bank details); Claude never holds payment credentials in this repository.
