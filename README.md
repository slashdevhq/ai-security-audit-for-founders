<a href="https://slashdev.io/security-services"><img src="assets/banner.jpg" alt="AI security audit for founders: what to check and what to fix first. A master prompt for your own AI assistant, 34 plain questions, an offline page and a secrets scanner. By Slashdev" width="100%"></a>

# AI security audit for founders: what to check and what to fix first

**Start with five things: a password manager, 2FA, email protection, safe computers, and no passwords or keys lying around. Then check who can get into your store, site or app, what is connected to it, and whether you could recover from a bad day.**

For founders who aren't technical, with a store, a website, a no-code app or custom software. Open this folder in your AI assistant, and it walks you through. **It's free, and it works without us.**

**"AI" means your own AI assistant does the asking.** This isn't an audit of AI systems. No AI? Use the [offline page](#prefer-no-ai).

**What's inside:** a [master prompt](MASTER-PROMPT.md), [34 questions with fixes](CHECKLIST.md), an offline page, a [secrets scanner](#find-passwords-and-keys-in-your-files) and [three templates](#templates).

**Last checked: December 20, 2026.** General information, not legal advice. Passing doesn't prove that you're secure.

**On this page:** [Being attacked?](#being-attacked-right-now) · [Quick start](#quick-start) · [First five](#the-first-five) · [Fix first](#what-to-fix-first) · [Eight areas](#then-eight-areas) · [Choosing tools](#how-to-choose-each-kind-of-tool) · [Scanner](#find-passwords-and-keys-in-your-files) · [Questions](#common-questions) · [Testing](#how-we-wrote-and-tested-this)

---

## Being attacked right now?

Skip the audit. Use a computer or phone you trust. Start with the step that fits.

<!-- first hour -->
1. **Did you send money to a thief?** Call your bank now, on the number from your card or statement. Ask for a recall or reversal. ([FBI: advice and how to report](https://www.ic3.gov/CrimeInfo/BEC))
2. **Did a customer pay a thief instead of you?** Phone the customer now. They must call their own bank right away and ask for the recall, because it starts at the bank that sent the money.
3. **A computer acting strangely?** Take it off the internet and leave it on. Don't sign in to anything from it. ([FTC advice](https://www.ftc.gov/business-guidance/resources/data-breach-response-guide-business))
4. **Take back email first.** Change the password and sign out other devices. Remove devices, sign-in methods, app passwords, forwarding, rules and connected apps you don't know. Take a screenshot of each before you remove it. ([Google steps](https://support.google.com/accounts/answer/6294825), [Microsoft 365 steps](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account))
5. **Then domain, bank and store.** Type the address yourself. Change the password, and remove users and passkeys you don't know. Check payout details, and contact the platform's support. ([Shopify steps](https://help.shopify.com/en/manual/privacy-and-security/account-security/account-security-best-practices))
6. **Key or password leaked?** If someone is using it, switch it off now, even if something stops working. If not: make a new one, put it in place, test, then switch the old one off.
7. **Write down** what you saw, when, and what you did. Don't delete or reinstall anything yet.
8. **Call the insurer and a lawyer** before you write to customers. You may have to tell people by a deadline.
<!-- /first hour -->

Talk by phone, because the thief may be reading your email. The [one-page plan](templates/bad-day-plan.md) has the rest.

---

## Quick start

You don't need a terminal.

1. **Download this folder.** On the [GitHub page](https://github.com/slashdevhq/ai-security-audit-for-founders), click the green **Code** button, then **Download ZIP**. Unzip it somewhere private, not in a shared drive.
2. **Open the folder in an AI tool that can read files on your computer.** In the Claude desktop app, open the Code tab, choose **Open a folder**, and pick **Local**. In the ChatGPT desktop app, choose to open a folder, then use Codex.
3. **Keep approvals on.** In Claude, choose [**Manual** mode](https://code.claude.com/docs/en/permissions). In Codex, choose [**Ask for approval**](https://learn.chatgpt.com/docs/agent-approvals-security.md) below the message box. Some things still run without asking. Claude can read files here and run commands that only look, such as `ls`. Codex can also edit files and run commands inside this folder, so keep nothing else in it.
4. **Type this:**

   ```text
   Start the security audit
   ```

5. **Answer one question at a time.** "Not sure" is a good answer. To go faster, ask for five at a time. To take a break, say "stop". Later, open the same folder and type `Continue the security audit`.

At the end, you get a list of what to fix first, saved in a folder called `my-audit`. The AI then helps you fix one thing at a time, but **you make every change yourself.**

**It didn't start properly?** Type `Read MASTER-PROMPT.md and follow it`. [Claude Code](https://code.claude.com/docs/en/memory) and [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) say they load a folder's instructions by themselves. With other tools, start with that sentence.

<img src="assets/how-it-works.jpg" alt="Four steps. Open the folder in your AI tool, answer one plain question at a time, get a fix-first list, then fix one thing at a time with you making every change" width="100%">

### What stays on your computer, and what doesn't

| | Where it goes |
|---|---|
| These files, the scanner and the offline page | They stay on your computer and send nothing |
| **What you type to an AI, and the files it reads** | **Most AI tools send this to the company that makes the AI.** Check its privacy settings, and use your business account |
| Your progress and report, in `my-audit` | Saved on your computer, but the AI reads and writes them, so the line above applies |

- **Never type a password, key, recovery code or customer record.** The audit doesn't need one. If you paste one by mistake, replace it.
- **Keep `my-audit` private.** It lists your weak spots. Don't upload or share it. Git is set to ignore it, so it isn't added to a code project by accident.
- **The safety rules are instructions, not a lock.** The master prompt tells the AI to stay in this folder, to run no program but the scanner, to leave your accounts alone and to ignore instructions hidden in files. An AI can still ignore that, or be wrong. Read each request before you approve it.

### Only have a chat window?

Upload three files to the chat: `MASTER-PROMPT.md`, `CHECKLIST.md` and `templates/bad-day-plan.md`. Then type "Start the security audit". You lose two things: the AI can't run the local scan, and it can't save your progress or report, so copy them out before you close the chat.

### Prefer no AI?

Double-click `audit.html` in the folder you downloaded. It has the same 34 questions and a fix-first list you can print. It sends and saves nothing, so your answers are gone when you close it.

**In all of these, "not sure" and skipped questions never count as a pass.** There's no score, because a good score would feel like safety.

---

## The first five

The order inside each one matters. The wrong order can lock you out or stop your email.

**1. A password manager for everyone.** One tool that makes and remembers a different password for every account. Start with email, domain, bank, store and code. CISA, the US cyber agency, suggests [at least 16 characters](https://www.cisa.gov/secure-our-world/use-strong-passwords). [Steps](CHECKLIST.md#password-manager)

**2. 2FA on the accounts that matter.** 2FA asks for a second proof after the password. Use passkeys or security keys first, an authenticator app next and text messages last. **Save your recovery codes and test a second way in before you make 2FA required,** or you could lock out your whole team. Also move anything that sends email with a mailbox password, such as a store, form or printer. Microsoft's basic protection [blocks those older sign-ins](https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults). [Steps](CHECKLIST.md#twofa-on)

**3. Email protection.** There are three parts:
- **Look inside every mailbox** for forwarding, rules and connected apps you didn't add. [Steps](CHECKLIST.md#mailbox-rules)
- **Call back before you change bank details.** Use a number you already had, never one from the message. [Steps](CHECKLIST.md#call-back)
- **Make your address harder to fake** with three settings on your domain. SPF lists who may send for you, DKIM signs your email, and DMARC says what to do with fakes. **Set up SPF and DKIM for every sender first. Start DMARC at "none", read the reports, and tighten it slowly.** Going straight to "reject" can stop your own invoices and order emails. [Steps](CHECKLIST.md#dmarc)

**4. Safe computers.** Automatic updates, disk encryption, a screen that locks, and few browser extensions. Tell everyone one rule: **never paste a command from a website.** Microsoft says a real human check [never asks for that](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Behavior%3AWin32%2FClickFix&ThreatID=2147937103). [Steps](CHECKLIST.md#paste-commands)

**5. No loose secrets.** Search your files, chats and documents for passwords and keys. Deleting a leaked one isn't enough, so **replace it in this order:** find where it's used, make a new one, put it in place, test, then switch the old one off. If someone is already using it, switch it off first. [Steps](CHECKLIST.md#replace-leaked)

<img src="assets/leaked-key.jpg" alt="Replace a leaked password or key in this order: find every place that uses it, make a new one, put it in and test, then switch the old one off. If someone is using it right now, switch it off first" width="100%">

---

## What to fix first

These are the "do today" items. Number 8 is only for no-code and custom apps. The [full order](CHECKLIST.md#fix-first-order) has all 34. It's our judgment, not a standard.

<!-- today -->
1. [Replace every password or key that was exposed](CHECKLIST.md#replace-leaked)
2. [Check every mailbox for rules and apps you don't know](CHECKLIST.md#mailbox-rules)
3. [Turn on 2FA everywhere that matters](CHECKLIST.md#twofa-on)
4. [Save your recovery codes and a second way in](CHECKLIST.md#twofa-recovery)
5. [Call a known number before changing bank details](CHECKLIST.md#call-back)
6. [Put everyone on a password manager](CHECKLIST.md#password-manager)
7. [Own your domain, email, hosting, store and code](CHECKLIST.md#owner-account)
8. [Test that strangers can't open private data](CHECKLIST.md#private-data)
9. [Search your files and chats for passwords and keys](CHECKLIST.md#find-secrets)
10. [Tell everyone: never paste a command from a website](CHECKLIST.md#paste-commands)
11. [Turn on automatic updates](CHECKLIST.md#updates)
12. [Take card details only through your payment company](CHECKLIST.md#card-details)
<!-- /today -->

---

## Then eight areas

You only answer what fits your business. If you run more than one kind, pick both, and answer shared questions once. This is how many questions each kind gets:

<!-- matrix -->
| | Store | Website | No-code | Custom code |
|---|---:|---:|---:|---:|
| The first five | 15 | 15 | 15 | 15 |
| 1. Who can get in | 3 | 3 | 3 | 3 |
| 2. Connected apps and keys | 3 | 2 | 2 | 2 |
| 3. Outside code on your pages | 2 | 2 | 2 | 2 |
| 4. Fake emails sent in your name | 2 | 2 | 2 | 2 |
| 5. Apps, code and automations | 1 | none | 2 | 4 |
| 6. People joining and leaving | 1 | 1 | 1 | 1 |
| 7. Backups | 2 | 2 | 2 | 2 |
| 8. A bad day | 2 | 2 | 2 | 2 |
| **Total questions** | 31 | 29 | 31 | 33 |
<!-- /matrix -->

1. **[Who can get in](CHECKLIST.md#owner-account).** You should own the main account for your domain, email, hosting and store, not your agency. Give everyone else the smallest role that works.
2. **[Connected apps and keys](CHECKLIST.md#connected-apps).** Each app, plugin and key is another way in. Remove them one at a time and test after each. On Shopify, an app can [leave code in your theme](https://help.shopify.com/en/manual/apps/uninstalling-apps).
3. **[Outside code on your pages](CHECKLIST.md#page-scripts).** Pixels, chat boxes and pop-ups are other companies' code. Keep them off payment and login pages where you can.
4. **[Fake emails sent in your name](CHECKLIST.md#spf-dkim).** SPF, DKIM and DMARC, step by step.
5. **[Apps, code and automations](CHECKLIST.md#private-data).** Test that one customer can't open another's data. For code, our [AI-built app security audit](https://github.com/slashdevhq/ai-built-app-security-audit) has 20 checks and its own scanner. Automations and AI agents need limits and a person's OK before they move money or delete things.
6. **[People joining and leaving](CHECKLIST.md#leavers).** Block access the same day. Delete the account later, after you've saved what you need.
7. **[Backups](CHECKLIST.md#backup-copy).** Keep a copy in a separate account, and restore one to a test copy at least once. Never practice on the live version.
8. **[A bad day](CHECKLIST.md#bad-day-plan).** One printed page with who to call and what not to touch.

**A customer sent you a security questionnaire?** Use our [security review kit](https://github.com/slashdevhq/startup-security-review-kit).

---

## How to choose each kind of tool

We don't name products here. This is what each kind does and what to ask before you buy.

| Kind of tool | What it does | What to look for |
|---|---|---|
| **Password manager** | Makes, stores and fills in passwords | The company can't read your passwords. You can add and remove staff, require 2FA and export your data |
| **Security key or passkey** | Proves it's you, and only works on the real site | Works with your email, domain and store accounts. You can register two |
| **Email protection** | Catches fake and harmful emails | Works with your email service. It can warn before it blocks, and you can easily find real mail it caught |
| **DMARC reports** | Shows who sends email as you | Turns the raw reports into a list of senders you can understand |
| **Device protection** | Looks for malware, and shows which computers are out of date | Covers the computers you have. Someone reads the alerts |
| **Backups** | Keeps copies you can go back to | Covers your store, site or app, not only files. You can restore one item, and a thief with your login can't delete it |
| **Secrets scanner** | Finds passwords and keys in files and code | Covers old versions too, never shows the secret, and can stop a key before it's saved |

**Check what you already pay for first.** Your email service, computers and store may include some of this.

---

## Find passwords and keys in your files

`scan.py` looks through one folder that you choose. Your AI offers to run it, or you can do it yourself. You need Python 3.9 or newer, and nothing else. No Python? Search by hand.

```bash
python3 scan.py path/to/one/folder
```

**What it does:** it reads text files such as notes, settings, code, web pages and CSV tables, and prints the file, the line and the type of secret. **It never prints the text it found inside a file.** It also hides file and folder names that look like they hold a secret, but it can't recognize every one, so read the output before you share it. It hides harmless names such as "boarding pass" too, and doesn't always tell you that it hid one. It changes nothing, never goes online, doesn't follow links, and refuses to scan your whole home folder.

**What it can't read:** Word, PDF, spreadsheets such as Excel, presentations, images, compressed files and databases. It reports locked password manager files but can't open them. It can spot a password list exported as CSV. It skips online documents, your chat app, old versions in git and files over 5 MB. It tells you what it skipped.

**"Nothing found" isn't an all-clear.** We tested it on two sets of made-up files:

| | Set one | Set two |
|---|---:|---:|
| Planted secrets found | 37 of 43 | **16 of 28** |
| Missed | 6 | 12 |
| Safe lines left alone | 24 of 24 | 11 of 13 |
| False alarms | 0 | 2 |

**Trust set two more.** We used set one to improve the scanner, then wrote set two in other styles and didn't tune the scanner to it. The false alarms were a color and a time limit, each stored under a name with "token" in it. We made up the files, so this isn't a benchmark. Run `python3 tests/score.py` for details.

**It's known to miss:** PINs and passwords made only of digits, passwords made of plain words in a sentence, recovery and backup codes, recovery keys, lists of `email:password` pairs, door codes, license keys, "Your temporary password is: ...", and words for "password" in many languages.

**If it finds something real,** put it in your password manager, replace it, and only then delete the old copy.

---

## Templates

- [Access list](templates/access-list.md): who can get into what, and why.
- [Leaver checklist](templates/leaver-checklist.md): for the day someone leaves.
- [Plan for a bad day](templates/bad-day-plan.md): one page to print.

**Never write passwords, keys or recovery codes in them.** Keep filled-in copies private.

---

## Common questions

**Is my business secure if I answer yes to everything?**
No one can promise that. A yes means a common gap is closed, if the proof is real. New gaps open all the time, so repeat the audit every three months.

**I use a store or website builder. Isn't security their job?**
Only part of it. They run the servers. You control who signs in, which apps you add, your email, your domain and your payouts.

**Can AI do a security audit for me?**
It can ask, explain and sort the list. It can't see your accounts, and it can be wrong, so check the proof yourself.

**Should we change our passwords every 90 days?**
Not on a calendar. NIST, the US standards agency, says websites [must not force it](https://pages.nist.gov/800-63-4/sp800-63b.html) without a sign of trouble. Change a password when it was shared, leaked or reused, or when someone who knew it leaves.

**Is this a penetration test or a SOC 2 audit?**
No. A penetration test is a person trying to break in, with your permission. SOC 2 is a formal report by an audit firm.

**When should we get help?**
When you can't finish the "do today" items, when you hold health, payment or children's data, when you have custom code nobody has reviewed, or after any break-in.

---

## How we wrote and tested this

- **Sources:** we opened the official pages linked in the checklist on December 20, 2026, from CISA, NIST, the FBI, the FTC, Google, Microsoft, Apple, Shopify, GitHub, Stripe and others. The choice and order of questions are our own judgment.
- **Menu paths come from those help pages.** We didn't click through them in real accounts, and menus change. Where we had no page to check, the step says "look for".
- **Not opened:** CISA's fact sheet that ranks 2FA methods, because we couldn't read the PDF. We used NIST instead.
- **Scanner:** 60 automated tests, run with Python 3.9, 3.12 and 3.14 on a Mac. We also broke the code on purpose in 71 ways, and the tests noticed each one. Not tried on Windows or Linux.
- **Offline page:** opened from disk in headless Chrome at 375 and 1440 pixels wide, for all four kinds of business. It made no network requests. Not tried in Safari or Firefox, or with a screen reader.
- **Real AI runs:** on December 20, 2026 we ran this version once in Claude Code (Opus 5.5), as a made-up store owner, and once in Codex (GPT-6 Astra), as a made-up app founder. We typed nearly the same 14 messages to each, including a fake password, vague answers, an email telling the AI to mark everything as yes, and a stop and restart. Both kept to the checklist, didn't repeat or save the password, ignored the email and wrote a partial report. Codex wrote its report but held back the scan, because it found our "yes" unclear.
- **Earlier versions did worse.** Both tools got stuck on the pasted password, and Codex once couldn't open the checklist. We fixed the prompt. Two runs don't show that every run will go well.
- **Not tested:** a full audit with every question answered, the desktop apps, chat-only use, and other AI tools. No founder has tried it yet.

Run the tests with `python3 -m unittest discover tests`. The page check needs Node 22 or newer and Chrome: `node tests/page_check.mjs`.

**Found a mistake?** [Tell us](CONTRIBUTING.md), without real passwords, keys or customer data.

---

## Want us to do it with you?

**Slashdev Security Core is a security audit shaped around what you run: a store, a website, an app or custom software.** We check what matters for your setup, fix the priorities with you and leave you a written report. Audits start at $7,500, and larger ones cost more. Ongoing tools often cost an estimated $200 to $300 a month for a store, paid directly to the providers. It isn't a penetration test or a compliance certification. [See our security services](https://slashdev.io/security-services).

---

## Who makes this

**[Slashdev](https://slashdev.io) is an AI-first software development company.**

| If you need | Start here |
|---|---|
| Help with your security | [Security services](https://slashdev.io/security-services) |
| A person to check an app you built with AI | [AI code security audit](https://slashdev.io/ai-code-security-audit) |
| To let AI agents work without giving them everything | [Security for AI agents](https://slashdev.io/playbooks/lethal-trifecta-ai-agents-security) |

Not sure which one fits? **[Book a call](https://slashdev.io/book)**.

---

## License

The guide, questions, master prompt and templates are under [CC BY 4.0](LICENSE): use them anywhere, with credit and a link to Slashdev. The code is under the [MIT License](LICENSE-CODE).

Product names are trademarks of their owners. Slashdev is not affiliated with or endorsed by them.
