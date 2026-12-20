# Suggest a change

Corrections, better explanations, missed secrets and false alarms are welcome.

**Never post real passwords, keys, customer data, your own audit report or details of a break-in.** If you found a problem in another company's systems, tell that company in private.

## A question, step or menu path is wrong

Open an issue with the question, what should change, and a link to the service's **official** help page.

## The scanner missed something, or flagged a safe line

Open an issue with a **made-up** example in the same style.

## Changing the files yourself

1. The questions live in `data/questions.json`. Don't edit `CHECKLIST.md`, `audit.html` or the three lists in `README.md` by hand. The page's layout is in `src/audit.template.html`.
2. Run `python3 build.py` to rebuild everything.
3. Instructions for AI tools go in `MASTER-PROMPT.md` only. `AGENTS.md` and `CLAUDE.md` just point to it.
4. Run the tests:

   ```bash
   python3 -m unittest discover tests
   python3 tests/score.py
   node tests/page_check.mjs
   ```

5. If a score changes, update the README and `tests/test_scan.py`. Don't remove a missed secret to improve the score.

Keep the scanner read-only, offline and free of installs. Fake keys must be joined from parts, as in `tests/samples.py`, so nobody's scanner takes them for real ones. Don't add product recommendations.
