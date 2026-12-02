# Standard topics

The lead goes through this list after the reading pass. Each topic ends in one of three
states in the brief: **raised** (a row already covers it), **checked free** (a script result
is quoted in a row), or **not raised in your documents** (a new row, written as a question
for counsel, with the free check's result if there is one). Never drop a topic because the
documents are silent; silence is the finding.

Rules rest on the country and state. Say which jurisdictions the business sells into, or write
"jurisdiction not given". Every reading below is a question for counsel, not an answer.

| # | Topic | Standard question | Free check (`coverage_check.py`) | Needs a lawyer |
|---|---|---|---|---|
| 1 | Terms and policies | Are Terms, Privacy, Refund and Acceptable Use separate pages, linked from the footer, with a last-updated date? | Pages exist; last-updated text found | Whether they are enforceable where you sell |
| 2 | Promises vs product | Does any promise in Terms, Privacy, marketing or the pricing page conflict with what the product does now? | Strings such as "compliant", "only", "guaranteed", "100%" in public docs | Whether a claim is misleading |
| 3 | Refunds, trials, renewal | Does the refund text match the pricing page and billing? Are trial, renewal and cancellation timing stated? | Trial and day counts compared between pages | Auto-renewal consent rules by state |
| 4 | Personal data | Which exact fields are collected, where stored, for how long, and who can read them? | Data fields named in docs | Lawful basis; "sale" or "share" status |
| 5 | Processors | Does every vendor that sees personal data have a data agreement, and does the policy list them all, matching the code? | Vendor names in dependency manifests | Whether the agreements are adequate |
| 6 | Data requests | Can a person ask for access, export or deletion, who receives it, and how fast is it answered? (GDPR: about one month, extendable; some summaries say 30 days, so verify.) | Privacy contact and request address present | Deadlines and exemptions |
| 7 | Cookies and tracking | Does analytics load before a choice, and does Decline stop it? | Tracking scripts in the page source | Consent rules by region |
| 8 | Email | Do marketing emails have an unsubscribe link and a postal address, and is consent recorded? | Unsubscribe text in email templates | Whether an email counts as marketing |
| 9 | Children | Does any user have to be a minimum age, and is there an age line or gate? | Age wording in Terms | Child-privacy law that applies |
| 10 | Special data | Does the product touch health, finance, education or employment data? | Keywords in docs and schema | Sector rules |
| 11 | AI use | Is AI used on user data, does it make decisions about people, and does a vendor train on the data? | AI vendor names in manifests | Disclosure and risk rules |
| 12 | Open-source license of the product | Is there a LICENSE file, and does it match what the README says? | LICENSE present and named | What the license requires of you |
| 13 | Dependency licenses | Is every dependency's license known, and is any unknown, source-available (SSPL, BUSL) or copyleft (GPL, AGPL)? | License field in package manifests | Copyleft triggers, for example network use |
| 14 | Notices | Is there a NOTICE or credits file for third-party attributions? | NOTICE or credits file present | Whether attribution is complete |
| 15 | User content | Who owns what users upload or generate, and what license does the service take? | Ownership wording in Terms | Whether the license is enough |
| 16 | Takedowns | Is a copyright agent designated and listed, and is there a notice page and a process? | Notice page present; agent listing is manual (copyright.gov directory) | Counter-notice decisions; US-only rule |
| 17 | Brand | Is the product name cleared, and is the mark used correctly? | Trademark symbols in docs | Likelihood of confusion |
| 18 | Marketing claims | Is each factual, comparative, absolute or security claim backed by evidence on file? | Claim strings in docs | Whether evidence is enough |
| 19 | Security contact | Is there a way to report a vulnerability, and a stated response? | SECURITY.md or security.txt present | Safe-harbour wording |
| 20 | Breach | Is there a written plan and a named person for a data breach, and could you notify the regulator within 72 hours where GDPR applies? | Plan wording in docs | Notice deadlines and duties |
| 21 | Payments and tax | Who processes payments, what tax is collected, and are permits in place? | Payment vendor in manifests | Permit and registration duties |
| 22 | Vendors and contracts | What do the main vendor contracts say about liability, renewal notice, data and termination? | Contract files found | Cap, carve-outs, indemnity |
| 23 | Accessibility | Is there a stated standard, and has it been checked? | Accessibility statement present | Whether the claim is accurate |
| 24 | Contribution terms | For open source: do contributors grant the project rights (CLA or DCO)? | CONTRIBUTING mentions CLA or DCO | Whether the grant is enough |
| 25 | Entity and signers | Does the right legal entity appear in Terms, the privacy policy and billing? | Entity name found on each page | Who may sign |
| 26 | GDPR basics | If you have users in the EU or UK: is a lawful basis written down for each purpose, are records of processing kept (Article 30), and was a data protection impact assessment considered for high-risk processing? | Lawful-basis, records and impact-assessment wording in policy and docs | Which basis applies; whether an assessment is required |
| 27 | International transfers | Does personal data leave the EU or UK (for example to US vendors), and what covers it (adequacy decision, standard contractual clauses)? | Transfer wording in the policy; vendors from topic 5 | Whether the safeguard is valid and enough |
| 28 | EU and UK representative, DPO | If you have no EU or UK office, is a representative named, and is a data protection officer required or appointed? | Representative and DPO wording in the policy | Whether the duty applies to you |
| 29 | VAT and sales tax | In which countries and states do you sell, are you registered and charging tax where required, do invoices carry the tax details, and are consumer prices shown with or without tax? (EU digital sales: VAT is due where the customer is; one-stop-shop registration is an option; business customers may give a VAT number.) | VAT and sales-tax wording on pricing, terms and invoice templates | Registration thresholds, rates, filing; ask a tax adviser |
| 30 | EU AI Act | Does the product use AI that EU users meet, which role are you (builds the model, builds on someone's model, or uses it), does anything fall in a banned or high-risk class, are users told they are dealing with AI or AI-made content, and is staff AI literacy covered? (Duties start on different dates; check the current schedule.) | AI-disclosure and AI Act wording in policy, docs and site; AI vendors from topic 11 | Risk class, role, and which date applies |

## Warnings every brief carries

- This is preparation, not legal advice. Every legal reading is a question for counsel.
- Tax, privacy and AI rules change often and differ by country and state. Tax and AI Act questions go to a tax adviser or counsel who knows the place you sell into; do not give rates, thresholds or dates from memory.
- Rules differ by country and state. The DMCA is a US rule; the EU, the UK and others have separate takedown rules.
- Do not state "compliant" or "secure" without evidence. Use "Not found." for a missing fact.
- Over-flag. Missing a risk cannot be undone; a lawyer can discard a flag.
- Do not paste privileged advice into a shared ticket or channel. Make a separate "safe to post" note with only status, action and owner.
- A notice or counter-notice is signed under penalty of perjury; do not send one without a lawyer.
- Platform rules (app stores, card networks) go stale. Fetch the live page before relying on them.
