# The 34 questions

**How to use this:** answer yes, no, not sure or doesn't apply. "Not sure" is never a yes. The questions are numbered in an easy order to ask them, starting with the first five topics. Fix your open answers in the order of the fix-first list. Both orders are our judgment, not a standard.

**Look only at accounts, files and sites that belong to your business.** Don't write passwords, keys or recovery codes in your answers.

**Last checked: December 20, 2026.** Menus change, so if a step doesn't match your screen, open the linked help page. Prefer to click through it? Open [audit.html](audit.html) on your computer.

## Fix-first order

This is for your fixes, not for asking.

| | Fix | When | Store | Website | No-code | Custom code |
|---:|---|---|:---:|:---:|:---:|:---:|
| 1 | [Replace every password or key that was exposed](#replace-leaked) | Do today | yes | yes | yes | yes |
| 2 | [Check every mailbox for rules and apps you don't know](#mailbox-rules) | Do today | yes | yes | yes | yes |
| 3 | [Turn on 2FA everywhere that matters](#twofa-on) | Do today | yes | yes | yes | yes |
| 4 | [Save your recovery codes and a second way in](#twofa-recovery) | Do today | yes | yes | yes | yes |
| 5 | [Call a known number before changing bank details](#call-back) | Do today | yes | yes | yes | yes |
| 6 | [Put everyone on a password manager](#password-manager) | Do today | yes | yes | yes | yes |
| 7 | [Own your domain, email, hosting, store and code](#owner-account) | Do today | yes | yes | yes | yes |
| 8 | [Test that strangers can't open private data](#private-data) | Do today |  |  | yes | yes |
| 9 | [Search your files and chats for passwords and keys](#find-secrets) | Do today | yes | yes | yes | yes |
| 10 | [Tell everyone: never paste a command from a website](#paste-commands) | Do today | yes | yes | yes | yes |
| 11 | [Turn on automatic updates](#updates) | Do today | yes | yes | yes | yes |
| 12 | [Take card details only through your payment company](#card-details) | Do today | yes | yes | yes | yes |
| 13 | [Keep a separate copy of what you can't rebuild](#backup-copy) | Do this week | yes | yes | yes | yes |
| 14 | [Update your site, theme and plugins](#site-updates) | Do this week | yes | yes |  |  |
| 15 | [Install security updates for your software](#software-updates) | Do this week |  |  |  | yes |
| 16 | [Move key accounts to passkeys or security keys](#twofa-strong) | Do this week | yes | yes | yes | yes |
| 17 | [Turn on phishing protection and name who gets reports](#phishing-settings) | Do this week | yes | yes | yes | yes |
| 18 | [Encrypt computers and make them lock](#encryption-lock) | Do this week | yes | yes | yes | yes |
| 19 | [Cut down browser extensions](#extensions) | Do this week | yes | yes | yes | yes |
| 20 | [Set a rule for what never goes into chats or AI tools](#ai-and-chat) | Do this week | yes | yes | yes | yes |
| 21 | [Give each person their own login](#shared-logins) | Do this week | yes | yes | yes | yes |
| 22 | [List who has access, and cut what they don't need](#who-has-access) | Do this week | yes | yes | yes | yes |
| 23 | [Lock your domain and set it to renew](#domain-lock) | Do this week | yes | yes | yes | yes |
| 24 | [Review connected apps and remove unused ones](#connected-apps) | Do this week | yes | yes | yes | yes |
| 25 | [List every script and pixel on your pages](#page-scripts) | Do this week | yes | yes | yes | yes |
| 26 | [Set up SPF and DKIM for every sender](#spf-dkim) | Do this week | yes | yes | yes | yes |
| 27 | [Have your code checked by someone else](#code-review) | Do this week |  |  |  | yes |
| 28 | [Put limits and approvals on automations and AI agents](#automations) | Do this week | yes |  | yes | yes |
| 29 | [Close access the day someone leaves](#leavers) | Do this week | yes | yes | yes | yes |
| 30 | [Raise DMARC in steps until it blocks fakes](#dmarc) | Do this month | yes | yes | yes | yes |
| 31 | [List your API keys and limit each one](#limited-keys) | Do this month | yes |  | yes | yes |
| 32 | [Restore a backup and check that it works](#restore-test) | Do this month | yes | yes | yes | yes |
| 33 | [Write and print a one-page plan for a bad day](#bad-day-plan) | Do this month | yes | yes | yes | yes |
| 34 | [Send sign-in and payout alerts to people who read them](#alerts) | Do this month | yes | yes | yes | yes |
| | **Questions to answer** | | 31 | 29 | 31 | 33 |

If you run more than one kind, answer the questions for each, but shared questions only once.

---

## Passwords

<a id="password-manager"></a>

### 1. Does everyone who works in the business use a password manager, with a different password for every account?

**Do today** (fix-first number 6). For: everyone.

**Why it matters:** When one website leaks its passwords, thieves try the same ones everywhere else. If a password is reused, one leak opens several of your accounts.

**How to check:**

- Ask each person, including contractors, where they keep their work passwords. A notebook, a spreadsheet or 'I remember them' is a no.
- Ask if the passwords for email, domain, bank and store are each used only once.

**How to fix, in this order:**

1. Choose one password manager with a business plan. The README explains what to look for.
2. Give each person their own login to it. Protect it with a long password they use nowhere else (CISA says at least 16 characters) and with 2FA.
3. Save its recovery method somewhere safe that isn't inside the password manager.
4. Move the important accounts first: email, domain, bank, store and code. Give each a new password made by the tool.
5. Change passwords when they may have leaked, not on a calendar. NIST says websites must not force regular changes without a reason.

**Take care:** If you lose the main password and the recovery method, you may lose everything inside. Test the recovery method before you move the important accounts. Changing an email password can also stop a form, store or printer that sends mail with it. Google cancels its app passwords when you change the main one. List those first.

**Good proof:** The member list of your password manager matches your list of people. Don't save screenshots that show passwords.

**Sources:** [CISA: Use strong passwords](https://www.cisa.gov/secure-our-world/use-strong-passwords), [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html), [Google: app passwords](https://support.google.com/accounts/answer/185833)

<a id="shared-logins"></a>

### 2. Does each person have their own login, with nothing shared by chat, email or spreadsheet?

**Do this week** (fix-first number 21). For: everyone.

**Why it matters:** With a shared login you can't tell who did what, and you can't remove one person without changing it for everyone.

**How to check:**

- List the accounts that two or more people sign in to with the same name.
- Ask how the last password or key was sent to someone.

**How to fix, in this order:**

1. Invite each person with their own user instead.
2. If a service only allows one login, share it through the password manager and write down who has it.
3. Once everyone has their own way in, change the old shared password.

**Good proof:** The users page of each main account shows one person per login.

**Sources:** [Shopify: account security best practices](https://help.shopify.com/en/manual/privacy-and-security/account-security/account-security-best-practices)

---

## 2FA

<a id="twofa-on"></a>

### 3. Is 2FA on, for every person, on your email, domain, money, store, website and code accounts?

**Do today** (fix-first number 3). For: everyone.

**Why it matters:** 2FA asks for a second proof after the password, such as a tap on a phone. A stolen password alone is then not enough.

**How to check:**

- Open the security page of each account and look for '2-step', 'two-factor' or 'passkey'. Start with email, because it can reset the others.
- In admin screens, look for a users list that shows who has it on. Don't go by memory.

**How to fix, in this order:**

1. Set up your own account first. Save the recovery codes and add a second way to sign in before you do anything else.
2. Have each person do the same.
3. Before you make it required, list everything that sends or reads email with a mailbox password: store apps, website forms, invoicing tools, scanners and printers. Move each one to a newer sign-in or a separate sending service, and send a test.
4. Only then make it required for everyone, if the service has that setting.
5. Google Workspace: Security, Authentication, 2-step verification. Check who has enrolled before you pick a date. If you choose a method that leaves out text messages and calls, people who still use those are locked out on that date. If you require security keys, know that Google doesn't offer app passwords to accounts that only use keys, so move any tool that needs one first.
6. Microsoft 365: Microsoft Entra admin center, Entra ID, Overview, Properties, Manage security defaults. If the page says Conditional Access is in use, stop and ask your IT person.
7. Shopify: each person turns it on for their own account. Only Shopify Plus stores can require it for everyone. Then most people can't log in until they've set it up, so warn them first.

**Take care:** Making 2FA required too early can lock people out, including you. Do it when an admin is at their desk to help. Microsoft's security defaults also block older mail sign-ins (IMAP, POP3 and SMTP), so a store, form, invoicing tool or printer that sends with a mailbox password stops. List and move each of those first. Never remove Conditional Access policies to follow this step.

**Good proof:** A dated list of accounts and people showing it's on. Never save the codes as proof.

**Sources:** [CISA: Turn on MFA](https://www.cisa.gov/secure-our-world/turn-mfa), [Google Workspace: deploy 2-step verification](https://knowledge.workspace.google.com/admin/security/deploy-2-step-verification), [Microsoft: security defaults](https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults), [Shopify: two-step authentication](https://help.shopify.com/en/manual/your-account/account-security/two-step-authentication), [Shopify Plus: requiring secure sign-in](https://help.shopify.com/en/manual/your-account/users/security/advanced-security-features/requiring-secure-sign-in), [Google: app passwords](https://support.google.com/accounts/answer/185833)

<a id="twofa-recovery"></a>

### 4. If you lost your phone today, could you still get into your main accounts?

**Do today** (fix-first number 4). For: everyone.

**Why it matters:** Without recovery codes, 2FA can lock out the owner as well as the thief.

**How to check:**

- For email, domain, money and store accounts, look for recovery or backup codes and a second sign-in method.
- Find where your codes are saved right now. 'Somewhere' is a no.

**How to fix, in this order:**

1. Add a second method, such as a spare security key or a passkey on another device.
2. Make recovery codes and keep them in your password manager or on paper in a locked place. Don't keep the only copy of your password manager's own codes inside it.
3. Google: Google Account, Security & sign-in, 2-Step Verification, Backup codes.
4. Shopify: click your store name, then your profile, then Recovery methods.
5. GitHub: Settings, Password and authentication, Recovery codes.
6. For business accounts, give a second person you trust their own admin login.

**Take care:** Making new codes cancels the old ones at Google and GitHub. Replace the saved copy at the same time.

**Good proof:** You've signed in once with the spare method, and a note says where the codes are. The note doesn't contain the codes.

**Sources:** [Google: backup codes](https://support.google.com/accounts/answer/1187538), [Shopify: recovery codes](https://help.shopify.com/en/manual/your-account/logging-in/secure-sign-in/recovery-codes), [GitHub: 2FA recovery methods](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication-recovery-methods)

<a id="twofa-strong"></a>

### 5. Do your most important accounts use a passkey or security key instead of text message codes?

**Do this week** (fix-first number 16). For: everyone.

**Why it matters:** A fake login page can trick you into typing a code. A passkey or security key only works on the real site. Text messages can also be redirected to a thief's phone.

**How to check:**

- Look at which method is on for email, domain, bank and store. If text messages are still a backup, a thief can choose them too.

**How to fix, in this order:**

1. Add a passkey or a security key. Add two, so that losing one doesn't lock you out.
2. Sign in with each one to check that it works.
3. Then remove text messages if the service allows it.
4. If passkeys aren't offered, use an authenticator app. If text messages are all you can get, they are still better than nothing.

**Take care:** Never remove your old method before the new one works on two devices.

**Good proof:** The security page of each account shows two strong methods.

**Sources:** [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html), [Shopify: passkeys](https://help.shopify.com/en/manual/your-account/logging-in/passkeys)

---

## Email and payments

<a id="mailbox-rules"></a>

### 6. Have you checked every mailbox for forwarding, rules and connected apps you don't recognize?

**Do today** (fix-first number 2). For: everyone.

**Why it matters:** Someone who gets into a mailbox can set up a hidden copy of your mail, or a rule that hides warnings from you. It can keep working after you change the password.

**How to check:**

- Gmail, on a computer: Settings, See all settings. Look at 'Forwarding and POP/IMAP' and 'Filters and Blocked Addresses'.
- Outlook: Settings, Mail, Rules. Look for a Forwarding page too.
- Google: myaccount.google.com/linkedapps shows apps that can reach your account.
- Look for rules that send mail outside the company, delete it, mark it as read or move it to odd folders.

**How to fix, in this order:**

1. Take a screenshot first. It's evidence.
2. If you didn't make the rule, treat the mailbox as broken into. Follow 'Being attacked right now?' in the README or at the top of audit.html.
3. Remove the rule, forwarding address or app.
4. In Microsoft 365, ask your admin to check for hidden rules and to set outside forwarding to Off. Microsoft says the default setting can behave differently from one organization to another.

**Take care:** Some forwarding is there on purpose, such as invoices sent to your accountant. Ask before you switch it off for everyone.

**Good proof:** A dated note for each mailbox: who checked, and what was there.

**Sources:** [Gmail: forwarding](https://support.google.com/mail/answer/10957), [Gmail: filters](https://support.google.com/mail/answer/6579?hl=en), [Google: linked apps](https://support.google.com/accounts/answer/13533235?hl=en), [Outlook: rules](https://support.microsoft.com/en-us/office/manage-email-messages-by-using-rules-in-outlook-c24f5dea-9465-4df4-ad17-a50704d66c59), [Microsoft 365: respond to a compromised account](https://learn.microsoft.com/en-us/defender-office-365/responding-to-a-compromised-email-account), [Microsoft 365: external forwarding](https://learn.microsoft.com/en-us/defender-office-365/outbound-spam-policies-external-email-forwarding)

<a id="call-back"></a>

### 7. Does everyone call a known phone number before paying a new account or changing bank details?

**Do today** (fix-first number 5). For: everyone.

**Why it matters:** Thieves send invoices and 'our bank details have changed' emails that look right, sometimes from a real mailbox they broke into.

**How to check:**

- Ask the person who pays the bills what they'd do with an email from you asking for an urgent payment.
- Look at the last change of bank details. Did someone call?

**How to fix, in this order:**

1. Write one rule and tell everyone: we call before we pay a new account or change bank details, whoever is asking.
2. Use a number you already had. Never use one from the message.
3. Use the same rule for payroll changes, gift cards and requests 'from the founder'.
4. Have a second person approve payments above an amount you choose.

**Good proof:** The written rule, and a note of who you called for the last change.

**Sources:** [FBI IC3: business email compromise](https://www.ic3.gov/CrimeInfo/BEC)

<a id="phishing-settings"></a>

### 8. Are your email service's phishing and spoofing protections on, and does everyone know how to report a bad email?

**Do this week** (fix-first number 17). For: everyone.

**Why it matters:** Phishing is a fake message that tries to get a password, a payment or a click. Your email service can catch some of it, but only if the protections are on.

**How to check:**

- As the email admin, look for settings called phishing, spoofing or safety.
- Microsoft 365: in Microsoft Defender, Email & Collaboration, Policies & rules, Threat policies, Anti-phishing.
- Ask three people what they'd do with a strange email.

**How to fix, in this order:**

1. Turn on warnings for senders who are new, unverified or pretending to be someone in your company. Start with a warning or the spam folder rather than deleting.
2. Pick one person who gets suspicious emails, and tell everyone to report without being blamed.
3. Open important sites from a bookmark, not from a link in an email.

**Take care:** Strict filters also catch real mail. Check the spam or quarantine folder every day for the first week.

**Good proof:** A dated screenshot of the settings, and the name of the person who gets reports.

**Sources:** [Microsoft 365: anti-phishing policies](https://learn.microsoft.com/en-us/defender-office-365/anti-phishing-policies-about)

---

## Computers and phones

<a id="updates"></a>

### 9. Do all computers and phones used for work install updates by themselves?

**Do today** (fix-first number 11). For: everyone.

**Why it matters:** Updates fix known holes. Once a fix is public, attackers know what to look for on machines that don't have it.

**How to check:**

- On each device, open the system settings and look for software updates. Check the date of the last one.
- Check the browser too, and any personal device used for work.

**How to fix, in this order:**

1. Turn on automatic updates for the system, the browser and apps.
2. Restart when it asks. Many updates wait for that.
3. Replace devices that no longer get security updates, or stop using them for work.

**Take care:** Back up before a big system upgrade, and check that your main work apps support it.

**Good proof:** A list of devices with the owner, the system version and the date you checked.

**Sources:** [CISA: Update software](https://www.cisa.gov/secure-our-world/update-software)

<a id="encryption-lock"></a>

### 10. Are work computers encrypted, and do they lock by themselves after a few minutes?

**Do this week** (fix-first number 18). For: everyone.

**Why it matters:** Without encryption, someone with a stolen laptop can read the files on it without your password.

**How to check:**

- Mac: Apple menu, System Settings, Privacy & Security, FileVault.
- Windows: Settings, Privacy & security, Device encryption. If it's missing, the device may not support it, or you may not be an administrator.
- Leave the computer alone and see how long it takes to lock.

**How to fix, in this order:**

1. Make sure you have a recent backup.
2. Turn encryption on and save the recovery key somewhere that isn't that computer.
3. Set the screen to lock after five minutes or less (our suggestion), with a password needed to open it.

**Take care:** Apple warns that if you forget both your login password and your recovery key, your files are lost forever. Save the key first.

**Good proof:** A dated screenshot that says encryption is on, for each computer. Don't include the recovery key.

**Sources:** [Apple: FileVault](https://support.apple.com/guide/mac-help/protect-data-on-your-mac-with-filevault-mh11785/mac), [Microsoft: device encryption](https://support.microsoft.com/en-us/windows/device-encryption-in-windows-cf7e2b6f-3e70-4882-9532-18633605b7df)

<a id="extensions"></a>

### 11. Do you know every browser extension on your work computers, and have you removed the ones you don't need?

**Do this week** (fix-first number 19). For: everyone.

**Why it matters:** Many extensions can read and change every page you open, including your email, bank and store admin. An extension can also be sold to a new owner.

**How to check:**

- Chrome: the More menu, Extensions, Manage extensions. Look at Details to see which sites each one can read.
- Other browsers: look for 'Extensions' or 'Add-ons'.

**How to fix, in this order:**

1. Remove anything you don't recognize or haven't used lately.
2. Limit the rest to the sites they need, or to 'when you click'.
3. Use a separate browser profile, with no extensions except your password manager, for banking and admin work.

**Take care:** Make sure your password manager is synced or backed up before you remove its extension.

**Good proof:** A short list of allowed extensions, with the date each person checked.

**Sources:** [Chrome: manage extensions](https://support.google.com/chrome_webstore/answer/2664769?hl=en)

<a id="paste-commands"></a>

### 12. Does everyone know never to paste a command from a website, pop-up or 'prove you're human' page into their computer?

**Do today** (fix-first number 10). For: everyone.

**Why it matters:** Fake error messages and fake human checks tell people to paste a command. The person installs the malware themselves, so fewer warnings appear.

**How to check:**

- Ask each person: 'A page tells you to press Windows and R, or open Terminal, and paste something. What do you do?' The right answer is to close the page.

**How to fix, in this order:**

1. Send everyone this: 'A real human check never asks you to paste a command. Close the page and tell me.'
2. If someone already did it, disconnect that computer from the internet and leave it on. From another device, change the passwords used on it and sign out everywhere, starting with email. Then get help with the computer.

**Take care:** Developers do paste commands as part of their work. They should use the tool's official page and read the command first.

**Good proof:** The message you sent and the date.

**Sources:** [Microsoft: fake human checks on Windows](https://www.microsoft.com/en-us/wdsi/threats/malware-encyclopedia-description?Name=Behavior%3AWin32%2FClickFix&ThreatID=2147937103), [Microsoft: the same trick on a Mac](https://www.microsoft.com/en-us/security/blog/2026/08/05/macos-clickfix-campaign-learned-hide/)

---

## Secrets

<a id="find-secrets"></a>

### 13. Have you searched your files, shared documents, chats and code for passwords and keys?

**Do today** (fix-first number 9). For: everyone.

**Why it matters:** People paste passwords into notes 'just for now'. Anyone who gets into that folder or chat gets those accounts too.

**How to check:**

- Run scan.py on one project or export folder at a time. It misses some secrets, and it can't read Word, PDF, spreadsheets, images or online documents.
- In your shared drive and chat app, search for: password, login, api key, secret, token.
- Look in the downloads folder for exported password lists and delete them once they're safely in the password manager.

**How to fix, in this order:**

1. Put each secret you find in the password manager.
2. Replace it, in the safe order under 'Replace every password or key that was exposed'.
3. Then delete the old copy. Check the trash and file history too.

**Take care:** Don't delete the only copy of a working password or key. Save it or replace it first.

**Good proof:** The date, the places you searched and the number of secrets replaced.

**Sources:** [Stripe: check your code and files for keys](https://docs.stripe.com/keys-best-practices)

<a id="ai-and-chat"></a>

### 14. Is there a clear rule about what nobody may paste into chats, documents or AI tools?

**Do this week** (fix-first number 20). For: everyone.

**Why it matters:** Text you paste may be stored, searched or seen by others. With AI tools, it depends on the product, the plan and the settings.

**How to check:**

- Ask the team which AI tools they use for work, and with which account.
- Read the data page for the exact plan you pay for. 'We don't train on it' and 'we don't store it' are different promises.

**How to fix, in this order:**

1. Write the rule: no passwords, keys, recovery codes, card numbers or customer records in chats, documents or AI tools.
2. List the AI tools people may use, and use company accounts for them.
3. Use made-up data when you ask for help with a spreadsheet or an app.
4. If a secret was pasted somewhere, replace it.

**Good proof:** The written rule and the list of allowed tools, with a date.

**Sources:** [Stripe: don't share keys by chat or email](https://docs.stripe.com/keys)

<a id="replace-leaked"></a>

### 15. Have you replaced every password or key that you know was shared, pasted or leaked?

**Do today** (fix-first number 1). For: everyone.

**Why it matters:** Deleting a message, a file or a line of code doesn't take back a secret that someone may have copied. Only replacing it does.

**How to check:**

- Think about passwords or keys sent by email or chat, shown on a shared screen, pasted into an AI tool, saved in code or known by someone who left.
- For each one, look for the date it was last replaced. If you can't tell, the answer is 'not sure'.

**How to fix, in this order:**

1. If you see charges, emails or changes you didn't make, switch the old key off now, even if that breaks something for an hour.
2. If not, replace it today in this order: find everywhere it's used, make the new key, put it in each place, test a real task, then switch the old key off.
3. Some services let both keys work for a while. Stripe allows up to 7 days. Choose the shortest time you need.
4. Check that service's logs and bills since the day it leaked.
5. If it was saved in code, replacing it matters more than cleaning the history. GitHub says the same.

**Take care:** Switching a key off before the new one is in place can stop payments, emails or orders.

**Good proof:** A list with the name of each key, the date it was replaced and the date the old one was switched off. Never the key itself.

**Sources:** [Stripe: rotate a key safely](https://docs.stripe.com/keys), [Stripe: exposed keys](https://docs.stripe.com/keys-best-practices), [GitHub: removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

---

## Who can get in

<a id="owner-account"></a>

### 16. Do you, and not an agency or freelancer, own the main account for your domain, email, hosting, store and code?

**Do today** (fix-first number 7). For: everyone.

**Why it matters:** Whoever owns the main account can lock you out. The domain matters most, because it controls your website and your email.

**How to check:**

- Sign in to each one yourself and open the owner or billing page. If you can't, the answer is no.
- Check that the account's email and card belong to the business.
- *A no-code app:* Include the no-code tool itself, its database and any automation tool.
- *Custom code:* Include the code repository, the hosting, the database, the app stores and the AI service.

**How to fix, in this order:**

1. Ask for the ownership to be transferred to a business account you control, with 2FA on.
2. For a domain, the contact details change too. Expect an email with a link to confirm the change. To be sure it's real, sign in to your domain company's site yourself and have it send the email again. Then use the link in the newest one. If you're unsure, ask its support. Do it within a few days, and check that the domain shows as verified. After about 15 days without an answer, many companies suspend the domain, and your site and email stop. Some undo the change after 7 days instead.
3. Give the agency or freelancer their own limited login.
4. Check that you can sign in and that everything works before you remove their old access.

**Take care:** Don't rush a domain transfer. Write down all its DNS records first, since a lost record can stop your website or email.

**Good proof:** A dated list that names the owner of each account.

**Sources:** [ICANN: what domain owners need to know](https://www.icann.org/en/blogs/details/do-you-have-a-domain-name-heres-what-you-need-to-know-26-3-2018-en), [ICANN: rules for domain companies](https://www.icann.org/resources/pages/approved-with-specs-2013-09-17-en), [Namecheap: verify a domain](https://www.namecheap.com/support/knowledgebase/article.aspx/9305/5/whois-verification-process/), [Squarespace: verify a domain](https://support.squarespace.com/hc/en-us/articles/205812218-Verify-your-Squarespace-managed-domain)

<a id="who-has-access"></a>

### 17. Do you know everyone who can get into your main accounts, and does each person have only what they need?

**Do this week** (fix-first number 22). For: everyone.

**Why it matters:** Every admin login is another way in. Old contractors and test users are easy to forget.

**How to check:**

- Open the users or members page of each main account and fill in templates/access-list.md.
- Mark anyone you don't know, anyone who has left and anyone who is an admin without needing to be.
- *An online store:* Shopify: Settings, Users. Use the user type filter to see collaborators. Look first at who can change payouts and install apps.
- *A website:* Check the website's own admin users, then the hosting and domain accounts.
- *A no-code app:* Check who can edit the app, and who can open its database.
- *Custom code:* Check the code repository, hosting, database and app store accounts.

**How to fix, in this order:**

1. Ask about names you don't know before you remove them. One may be a connection your site needs.
2. Remove people who have left.
3. Lower the rest to the smallest role that lets them work. Keep two admins, so one lost phone doesn't lock you out.
4. Look again every three months (our suggestion).

**Take care:** Never remove the last admin or the account owner.

**Good proof:** The access list, with the date of the last review.

**Sources:** [Shopify: collaborator accounts](https://help.shopify.com/en/manual/your-account/users/security/collaborator-accounts)

<a id="domain-lock"></a>

### 18. Is your domain locked against transfers, set to renew by itself and registered with contact details you check?

**Do this week** (fix-first number 23). For: everyone.

**Why it matters:** If the domain expires or is stolen, your website and email go with it.

**How to check:**

- In the account where you bought the domain, look for 'transfer lock', 'auto-renew' and 'contact details'.
- Check the date the saved card expires.

**How to fix, in this order:**

1. Turn on 2FA, the transfer lock and auto-renew.
2. Use a contact email that doesn't depend on this domain, and check it often. Expect an email with a link to confirm the change. To be sure it's real, sign in to your domain company's site yourself and have it send the email again. Then use the link in the newest one. If you're unsure, ask its support. Do it within a few days, and check that the domain shows as verified. After about 15 days without an answer, many companies suspend the domain, and your site and email stop. Some undo the change after 7 days instead.
3. Keep the saved card up to date, and put the renewal date in two calendars.

**Take care:** Don't ignore the email that asks you to confirm new contact details. Fake ones exist too, so ask for a new one from inside your account. And don't change nameservers or DNS records as part of this. You don't need to, and it can take your site and email offline.

**Good proof:** A dated screenshot showing the lock, auto-renew and expiry date.

**Sources:** [ICANN: what domain owners need to know](https://www.icann.org/en/blogs/details/do-you-have-a-domain-name-heres-what-you-need-to-know-26-3-2018-en), [ICANN: rules for domain companies](https://www.icann.org/resources/pages/approved-with-specs-2013-09-17-en), [ICANN: domain renewal](https://www.icann.org/resources/pages/domain-name-renewal-expiration-faqs-2018-12-07-en), [Namecheap: verify a domain](https://www.namecheap.com/support/knowledgebase/article.aspx/9305/5/whois-verification-process/), [Squarespace: verify a domain](https://support.squarespace.com/hc/en-us/articles/205812218-Verify-your-Squarespace-managed-domain)

---

## Connected apps and keys

<a id="connected-apps"></a>

### 19. Have you reviewed every app, plugin and connection in the last three months, and removed the ones you don't use?

**Do this week** (fix-first number 24). For: everyone.

**Why it matters:** Each one can reach part of your business, even if nobody has used it for a year. If its maker is broken into, your data may go too.

**How to check:**

- Open the list of apps, plugins or integrations. For each, write down who uses it and what it can read or change.
- Do the same for apps connected to your email account.
- *An online store:* Shopify: Settings, Apps, then the app. Look for 'Activity and permissions' or 'Access and permissions'. Some stores show access the app hasn't used for 30 days.
- *A website:* WordPress says to delete plugins you don't use, and to get them only from its own directory or well-known companies.
- *A no-code app:* Look at connected accounts and installed plugins in the editor, and at each automation tool.
- *Custom code:* Look at what is connected to your code repository and hosting. A developer should review the code packages too.

**How to fix, in this order:**

1. Write down what each app does. If nobody knows, ask before you remove it.
2. Export data you need. Some apps delete it when you remove them.
3. Make a copy of your theme, site or app.
4. Remove one app at a quiet time, then test a real order, form or login.
5. Cancel the subscription if it's billed separately, then do the next one.

**Take care:** Removing an app can break a page or a workflow, and may leave its code behind. Never remove several at once.

**Good proof:** The app list with an owner and a reason for each, and the date.

**Sources:** [Shopify: managing apps](https://help.shopify.com/en/manual/apps/managing-apps), [Shopify: uninstalling apps](https://help.shopify.com/en/manual/apps/uninstalling-apps), [WordPress: hardening](https://developer.wordpress.org/advanced-administration/security/hardening/)

<a id="limited-keys"></a>

### 20. Do you have a list of your API keys, each with one job and only the access it needs?

**Do this month** (fix-first number 31). For: an online store, a no-code app, custom code.

**Why it matters:** An API key is a password that one program uses to talk to another. A full-access key that leaks gives away everything at once.

**How to check:**

- In each service, look for 'API keys', 'tokens', 'custom apps' or 'developers'. Write down the name and purpose of each, never the key.
- Mark keys that can do everything and keys nobody can explain.

**How to fix, in this order:**

1. Make a new key with less access for one job, put it in place and test it.
2. Then switch the old full-access key off.
3. Do one key at a time, and write down the date and owner.

**Take care:** A key nobody recognizes may still run your checkout or emails. Look at when it was last used before you switch it off.

**Good proof:** The key list: name, purpose, access, owner and date. Never the key.

**Sources:** [Stripe: keys and permissions](https://docs.stripe.com/keys)

<a id="site-updates"></a>

### 21. If you install your own site updates, are the platform, theme and every plugin up to date?

**Do this week** (fix-first number 14). For: an online store, a website.

**Why it matters:** Attackers look for sites running old versions with known holes. Some platforms update themselves. With WordPress and similar tools, someone has to make sure it happens.

**How to check:**

- Look for an 'Updates' page in the site's admin.
- Look for plugins or themes that haven't had a new version in a long time.
- If your platform does all of this for you and you added no code yourself, answer 'doesn't apply'.

**How to fix, in this order:**

1. Make a full backup first, with both files and database.
2. Update on a test copy if you have one. Then update the real site at a quiet time.
3. Check the home page, a form and the checkout.
4. Delete plugins and themes you don't use. Replace ones that are no longer looked after.

**Take care:** An update can break a page. Don't start without a backup you know how to restore.

**Good proof:** The updates page with nothing waiting, and the date.

**Sources:** [WordPress: hardening](https://developer.wordpress.org/advanced-administration/security/hardening/)

---

## Outside code on your pages

<a id="page-scripts"></a>

### 22. Can you name every script, pixel and widget on your pages, and say why it's there?

**Do this week** (fix-first number 25). For: everyone.

**Why it matters:** A chat box, an ad pixel or a pop-up is someone else's code running on your page. If that company is broken into, the code may read what your customers type.

**How to check:**

- Look in your site's settings for custom code, pixels, tracking, customer events and tag managers.
- Ask your marketing person or agency for their list, and compare the two.
- *An online store:* Shopify: look at 'Customer events' in the admin, then at the theme for code left by old apps.

**How to fix, in this order:**

1. For each one, write down the owner and the reason.
2. Remove the ones with no owner, one at a time. Then test the page, the checkout and your sales tracking.
3. Keep them off payment and login pages unless they're needed there.
4. Limit who can add new ones, including in your tag manager.

**Take care:** Removing a script can stop ad tracking, the cookie banner or a form. Save a copy of the code before you delete it.

**Good proof:** The script list with an owner and a reason for each, and the date.

**Sources:** [Stripe: why outside scripts are a risk](https://docs.stripe.com/security/guide), [Shopify: pixels and customer events](https://help.shopify.com/en/manual/promoting-marketing/pixels/overview), [Google Tag Manager: manage users](https://support.google.com/tagmanager/answer/6107011)

<a id="card-details"></a>

### 23. Do customers type card details only into your payment company's own page or form?

**Do today** (fix-first number 12). For: everyone.

**Why it matters:** If card numbers never pass through your site, forms or inbox, you have far less to protect and far less to lose.

**How to check:**

- If you never take card payments, answer 'doesn't apply'.
- Pretend to buy something. Is the card box provided by your payment company, or is it a normal form you built?
- Look for card numbers in emails, chat, form results and order notes.

**How to fix, in this order:**

1. Use your payment company's hosted checkout or its own form.
2. Test it, then switch the old form off.
3. Tell staff never to take card numbers by email or chat.
4. If you find saved card numbers, stop collecting them and ask your payment company how to deal with the ones you have.
5. Ask your payment company which PCI form applies to you. PCI is the card industry's security standard.

**Take care:** A payment form placed inside your page still depends on the other scripts on that page.

**Good proof:** A note of which payment page or form you use, and your current PCI form if you need one.

**Sources:** [Stripe: integration security guide](https://docs.stripe.com/security/guide), [PCI Council: scripts on payment pages](https://www.pcisecuritystandards.org/faq/articles/Frequently_Asked_Question/how-does-an-e-commerce-merchant-meet-the-saq-a-eligibility-criteria-for-scripts/)

---

## Fake emails sent in your name

<a id="spf-dkim"></a>

### 24. Are SPF and DKIM set up for every service that sends email from your domain?

**Do this week** (fix-first number 26). For: everyone.

**Why it matters:** SPF lists who may send email for your domain. DKIM adds a signature that shows the email is real. Without them, it's easier to fake your address, and your own email may go to spam.

**How to check:**

- List everything that sends email as you: mailboxes, store, newsletter, invoices, support, forms and your app.
- In each service, look for 'domain authentication' or 'verify domain'. It should say verified.
- If you can, send a test email from each one to a mailbox you own. Open the message details and look for SPF, DKIM and DMARC results.

**How to fix, in this order:**

1. Save a copy of your DNS records first. DNS is the settings page for your domain.
2. Add the exact records each service gives you.
3. For SPF, edit the one record you already have. A domain with two SPF records fails the check.
4. Wait for the changes to spread, then send the test emails again.

**Take care:** A wrong DNS change can stop your email. Change one thing at a time, and keep the old value so you can put it back.

**Good proof:** The list of senders with 'verified' next to each, and the date you tested.

**Sources:** [Google Workspace: set up SPF](https://knowledge.workspace.google.com/admin/security/set-up-spf), [SPF standard (RFC 7208)](https://www.rfc-editor.org/rfc/rfc7208.txt), [Microsoft 365: set up DMARC](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure)

<a id="dmarc"></a>

### 25. Does your DMARC record tell other mail services to block fakes, after you checked that your real email passes?

**Do this month** (fix-first number 30). For: everyone.

**Why it matters:** DMARC tells other mail services what to do with email that fails both checks. While it's set to 'none', it only sends reports and blocks nothing.

**How to check:**

- Look up the TXT record for _dmarc.yourdomain with a free DMARC lookup, or run: nslookup -type=TXT _dmarc.example.com
- p=none means watching only. p=quarantine means send to spam. p=reject means refuse.

**How to fix, in this order:**

1. First finish SPF and DKIM for every sender, and wait at least 48 hours.
2. Start with p=none and an address that receives the reports. Google suggests at least a week of clean reports. Wait longer if some of your email goes out monthly, such as invoices.
3. Fix every real sender that fails.
4. Move to p=quarantine for a small share of your email, then slowly to all of it. Keep reading the reports.
5. Move to p=reject last.

**Take care:** Going straight to quarantine or reject can stop your own invoices, order emails and newsletters. If real email goes missing, go back a step.

**Good proof:** The record itself, the date of each step and the last report you read.

**Sources:** [Google Workspace: DMARC rollout](https://knowledge.workspace.google.com/admin/security/recommended-dmarc-rollout), [Google Workspace: set up DMARC](https://knowledge.workspace.google.com/admin/security/set-up-dmarc), [Microsoft 365: set up DMARC](https://learn.microsoft.com/en-us/defender-office-365/email-authentication-dmarc-configure)

---

## Apps, code and automations

<a id="private-data"></a>

### 26. Have you tested that a stranger, or another customer, can't open someone's private data in your app?

**Do today** (fix-first number 8). For: a no-code app, custom code.

**Why it matters:** An app can look private and still hand over another customer's records to anyone who changes a link.

**How to check:**

- Use your own app and made-up data. Make two test customers, A and B, in two different browsers.
- As A, make something private. Copy its link, then open it as B and in a private window while signed out. Both should be refused.
- Do the same with an uploaded file and an admin page.
- *A no-code app:* Look for 'privacy rules', 'permissions' or 'sharing' in your tool. Check the database behind it and any public form or shared link.
- *Custom code:* The AI-built app audit has 20 code checks, with examples: https://github.com/slashdevhq/ai-built-app-security-audit

**How to fix, in this order:**

1. If it opens, treat it as urgent. Take that page or feature offline if you can.
2. Have the rule added on the server or in the database, not just by hiding a button.
3. Run the same test again.
4. Ask for the access logs, so you know if anyone used the hole. If they did, follow the plan for a bad day.

**Take care:** Test only your own app, with accounts you made.

**Good proof:** A dated note of the test: both accounts, what you tried and that it was refused.

**Sources:** [AI-built app security audit](https://github.com/slashdevhq/ai-built-app-security-audit)

<a id="software-updates"></a>

### 27. Does someone install security updates for the software your app is built on, and do you know the date of the last one?

**Do this week** (fix-first number 15). For: custom code.

**Why it matters:** Your app is built on other people's code: packages, a framework, a database and a server. When a hole in one becomes public, attackers look for apps that haven't updated.

**How to check:**

- Ask whoever looks after the code: when was the last security update for the packages, the framework, the database and the server? 'It works fine' is a no.
- Ask where alerts about unsafe packages go, and who reads them. GitHub calls these Dependabot alerts, and an admin has to turn them on.
- If a hosting company runs the servers for you, ask which parts it updates and which are yours.

**How to fix, in this order:**

1. Name one person, and a day each month for updates.
2. Turn on alerts for unsafe packages.
3. Make a backup. Update on a test copy first, and try the main tasks: sign in, pay, send an email.
4. Then update the live app at a quiet time, with a way to go back.
5. Start with fixes for holes that are already being used in attacks. CISA keeps a public list.
6. Plan to move off versions that no longer get security fixes.

**Take care:** An update can break your app. Never run it on the live app first, and don't install a brand new version the hour it comes out unless it fixes an urgent hole.

**Good proof:** The date of the last security update for each part, and the name of the person who does it.

**Sources:** [GitHub: Dependabot alerts](https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts), [CISA: known exploited vulnerabilities](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)

<a id="code-review"></a>

### 28. Has someone who didn't write your code checked its logins, database rules, payments and secret keys?

**Do this week** (fix-first number 27). For: custom code.

**Why it matters:** Code that works can still be unsafe. The person or AI that wrote it can miss the same thing twice.

**How to check:**

- Ask for the written result of the last review, and its date. 'The developer said it's fine' is a no.
- Ask if the code repository blocks secrets before they're saved, and if a second person approves changes.

**How to fix, in this order:**

1. Run the checks in our AI-built app audit, or have a developer do it.
2. Fix the 'stop launch' items first, on a test copy.
3. GitHub: ask your developer to turn on push protection, which stops known types of secrets before they're saved. For a repository, it's off until an admin turns it on.
4. Repeat after big changes to logins, payments or AI features.

**Take care:** Never let anyone test your live app until you've agreed in writing what they may do, and when.

**Good proof:** The dated report and the list of what was fixed.

**Sources:** [AI-built app security audit](https://github.com/slashdevhq/ai-built-app-security-audit), [GitHub: push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)

<a id="automations"></a>

### 29. Do your automations and AI agents need a person's OK before they pay, refund, delete or email many people?

**Do this week** (fix-first number 28). For: an online store, a no-code app, custom code.

**Why it matters:** An automation repeats a mistake very fast. An AI agent can also be steered by text inside an email, a web page or a file it reads.

**How to check:**

- List your automations and AI agents. For each, write down the worst thing it could do.
- Find out whose account it uses. If that's the owner's, it can do everything the owner can.

**How to fix, in this order:**

1. Add an approval step, a daily limit or both, starting with money and deletions.
2. Give it its own login with only the access it needs. Test that, then remove the owner's access.
3. Know where the off switch is, and write it in your plan for a bad day.

**Take care:** Test changes on a copy or with one record. A new approval step can hold up real orders.

**Good proof:** The list of automations with their limits, and a note of one test that stopped for approval.

**Sources:** [Stripe: keys and approvals for AI agents](https://docs.stripe.com/keys)

---

## People joining and leaving

<a id="leavers"></a>

### 30. When someone leaves, do you close all their access the same day, using a checklist?

**Do this week** (fix-first number 29). For: everyone.

**Why it matters:** Former staff, freelancers and agencies often keep working logins for months, simply because nobody looked.

**How to check:**

- Take the last person who left, including contractors. Look for them in each main account.
- Ask which shared passwords and keys they knew.

**How to fix, in this order:**

1. Use templates/leaver-checklist.md on their last day.
2. Block sign-in and sign them out everywhere first. Then move the files and email you need to keep.
3. Replace every shared password and key they knew, in the safe order.
4. Delete the account last, once you've moved what you need.
5. Give new people only the access they need, and give contractors an end date.

**Take care:** Deleting an account too early can lose files, email and automations that run as that person. Block first, delete later.

**Good proof:** A finished, dated checklist for the last person who left.

**Sources:** [Google Workspace: after an employee leaves](https://knowledge.workspace.google.com/admin/users/maintain-data-security-after-an-employee-leaves), [Microsoft 365: remove a former employee](https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/remove-former-employee)

---

## Backups

<a id="backup-copy"></a>

### 31. Is there a recent copy of everything you couldn't rebuild, kept in a separate account?

**Do this week** (fix-first number 13). For: everyone.

**Why it matters:** If your only backup sits inside the same account, one thief or one mistake can delete both.

**How to check:**

- List what would hurt to lose: products, orders, customers, website, database, documents and accounting.
- For each, write down where the copy is, how old it is and who can delete it.
- Ask your platform what it can restore for you. Keeping its own systems running isn't the same as a backup of your mistakes.
- *An online store:* Shopify: you can duplicate a theme, and export products to a file. The product file doesn't include the pictures. Export customers and orders too.
- *A website:* You need both the files and the database. On a website builder, ask what you can export.
- *A no-code app:* Export the data, and find out if you can export the app itself. Often you can't.
- *Custom code:* Back up the database and uploaded files. Your code is usually safe in its repository, but your data isn't there.

**How to fix, in this order:**

1. Follow the 3-2-1 rule from CISA: three copies, on two kinds of storage, with one somewhere else.
2. Make it automatic, with an alert when it fails.
3. Keep one copy offline or where the normal login can't delete it.
4. Protect backups like the real thing. They hold the same customer data.

**Take care:** An export to a laptop puts customer data on that laptop. Encrypt it and delete it when you no longer need it.

**Good proof:** The date, place and owner of the newest copy of each item.

**Sources:** [CISA: back up business data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data), [Shopify: duplicate a theme](https://help.shopify.com/en/manual/online-store/themes/managing-themes/duplicating-themes), [Shopify: export products](https://help.shopify.com/en/manual/products/import-export/export-products)

<a id="restore-test"></a>

### 32. Have you restored a backup in the last year and checked that the result works?

**Do this month** (fix-first number 32). For: everyone.

**Why it matters:** A backup you've never restored is a guess. It may be empty, incomplete or too slow to help.

**How to check:**

- Ask when someone last restored one. Ask for the date and what they found.

**How to fix, in this order:**

1. Pick a small part, such as ten products or one week of records.
2. Restore it to a separate test copy. Never practice on the live system.
3. Compare it with the original, and time how long it took.
4. Write down the steps, so someone else could do it. Delete the test copy if it holds customer data.

**Take care:** Restoring over the live version can wipe out newer orders. A test copy may also send real emails or charge real cards, so switch those off in it first.

**Good proof:** A note with the date, what you restored, how long it took and what was missing.

**Sources:** [CISA: back up business data](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data)

---

## A bad day

<a id="bad-day-plan"></a>

### 33. Is there a one-page plan for a bad day that you can open without your email or laptop?

**Do this month** (fix-first number 33). For: everyone.

**Why it matters:** People make costly mistakes when they're scared. A short plan tells them who to call and what not to touch.

**How to check:**

- Ask two people where the plan is. Could they reach it if email was down?
- Check that it lists the customer data you hold and where it is.

**How to fix, in this order:**

1. Fill in templates/bad-day-plan.md: bank, insurer, lawyer, domain, email and platform support.
2. Print it, and keep a copy at home.
3. Ask a lawyer now who you'd have to tell about leaked customer data, and how fast. It depends on where you and your customers are.
4. Practice for 30 minutes: 'Our email was broken into. What do we do first?'

**Take care:** Don't put passwords or recovery codes in the plan.

**Good proof:** The printed plan and the date you practiced.

**Sources:** [FTC: data breach response guide](https://www.ftc.gov/business-guidance/resources/data-breach-response-guide-business)

<a id="alerts"></a>

### 34. Would someone notice a strange sign-in, a new admin or a changed payout account the same day?

**Do this month** (fix-first number 34). For: everyone.

**Why it matters:** The longer someone is inside, the more they can take. A warning that goes to an unread inbox doesn't help.

**How to check:**

- Look for alert settings in your email, bank, store and domain accounts.
- Find out who gets them, and when that person last opened one.
- Look at the last month of sign-ins for places or devices you don't know.
- *An online store:* Shopify: Settings, General, Resources, Store activity log. For users, Settings, Users, Security.

**How to fix, in this order:**

1. Turn on alerts for new sign-ins, new admins, changed payout details and failed backups.
2. Send them to two people who read them.
3. Put ten minutes a month in the calendar to look at the sign-in and activity logs.

**Take care:** Fake security alerts are common. Don't use the link in the message. Open the site yourself.

**Good proof:** The date of the last look, and who did it.

**Sources:** [Shopify: activity logs](https://help.shopify.com/en/manual/shopify-admin/activity-logs), [Shopify: user activity and login history](https://help.shopify.com/en/manual/your-account/users/security/user-management-activity-log), [Google: secure a hacked account](https://support.google.com/accounts/answer/6294825)

---

Saying yes to everything doesn't prove that you're secure. This is general information, not legal advice. [Back to the guide](README.md)
