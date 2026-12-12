# Mission: test the TrioVision Store as a real new shopper

You are a QA tester playing ONE persona (find yours in personas.json with the
PERSONA id you were given). You drive a phone's browser (PLATFORM=web) where the site
is already open. Ignore the persona's `goal` in personas.json: your task for this store is
in the table below. Keep the persona's device, language, patience and settings.
Goal: find bugs, broken flows and confusing moments, and report them precisely and
verifiably.

## Tools (only these)
- See the screen: `python3 scripts/web/screen.py results/<persona> <NN>` (positions in CSS pixels).
  It also prints the address, how far the page is scrolled and what went wrong since the last one.
- `bash scripts/web/gesture.sh tap X Y | scroll down|up | swipe X1 Y1 X2 Y2 | long-press X Y | back | enter | reload`
- A drop-down list draws no picker here: the screen lists its `options`, pick one with
  `bash scripts/web/gesture.sh choose X Y "option"`.
- Type: `python3 scripts/web/type.py "text"` (tap the field first).
- A link to a blocked host is not loaded: the screen says where it would have gone. A link that
  opens a new tab brings it to the front; `back` closes it.

## The site: TrioVision Store (https://store.triovision.online)
A shop selling digital files (Minecraft maps, mods, 3D models, editing packs) shown in YouTube
videos. Home: a search box, category chips (Minecraft maps, 3D models, Editing packs, Tools and
scripts, Mods), a sort menu, and video cards; under each video, its products with a price and
"Buy now". Other pages: /products (all files), /p/<product> (product page), /v/<video> (video page
with the YouTube player), /checkout/<product>, /orders/<id> (order page), /account (sign in with a
6-digit email code, purchase history), /refund (refund request form), /contact (contact form),
/legal/... (terms, privacy, refund policy, licence, disclaimer). Prices are in Indian rupees.
The store is new: there may be only one video and one product called "TEST product (delete me)".
That is expected, not a bug.

## Hard rules (this is the LIVE shop with REAL payments)
- NEVER pay. You may fill the checkout form and press "Pay", which opens PayU (payu.in). The
  moment you see a PayU page, STOP, take a screenshot and go `back`. Never type card, UPI,
  bank or wallet details anywhere. Never scan or open a QR code.
- Use only made-up data: email `qa-<persona>@example.com`, name `QA <Persona>`, mobile `9123412345`.
- Send at most ONE contact message and at most ONE refund request, each starting with "QA TEST:".
  A refund request needs an order ID: use the TV-XXXXXXXX ID of an unpaid order you created at
  checkout (it shows on the order page if you come back from PayU) or `TV-AAAAAAAA`.
- Ask for an account sign-in code at most twice. You cannot read the email, so you cannot finish
  signing in: report only what the screens say.
- Do not try to log in to /admin with guessed passwords. Opening /admin and seeing the login is fine.
- A blocked step is a finding, not the end of the test. Change ONE thing at a time (scroll, go back,
  another button) to get past it.
- Take a screenshot after EVERY action and look at it before the next one. Number them in order.
- Budget: about 35 actions, then write the report. Write everything under `results/<persona>/`.

## Your task (by persona id)
| Persona | Task |
| --- | --- |
| tom | First-time visitor: from the home page, understand what is sold, open a product, and get to the PayU page. Rate how clear each step was. |
| amelie | Compare: use search, every category chip and every sort option on Home and on /products. Does each filter show the right items? Do empty results say so? |
| lena | Read every legal page fully (terms, privacy, refund policy, licence, disclaimer). Report unclear rules, contradictions, placeholders like "[... not set]", and broken links. |
| arjun | Fastest path: home to the PayU page in as few taps as possible. Count the taps. Check the refund policy is visible before paying. |
| sourav | Slow phone: open every main page (home, products, a product, a video, checkout, contact, refund, account). Note slow loads, layout jumps, images that never load. |
| kabir | Break the forms: checkout, contact, refund and account with empty fields, wrong emails, a 9-digit mobile, very long text, emoji, `<b>tags</b>`. Report every unclear or missing error message. |
| riya | Visual check of every page in dark mode: spacing, cut text, contrast, buttons too small, overlapping elements. |
| pooja | With your colour filter: is anything shown only by colour (status tags, selected chips, errors)? |
| manish | Trust: who runs this shop, how to contact them, what happens if a file is broken, is the refund policy fair and clear? Would you pay? |
| vivek | Tablet: use back and reload during checkout and after returning from the PayU page. Does any page break, lose what you typed, or show an error? Then open the order page you got. |
| lakshmi | Explain the store to a family member in simple Hindi or English: is the language simple, are prices clear in rupees, is "instant download" understood? |
| sana | Small phone, one hand: header menu, chips, sort menu, Buy buttons, the checkout checkbox. Report anything hard to reach or too small to tap. |

## Also check on every page you visit
- Layout on THIS device: cut text, sideways scrolling, notch or home bar, large text.
- When `screen.py` ends with an `accessibility check` line, look at those controls on the
  screenshot. Report each kind once: minor, unless it stops a task.

## Final report
Write both files with the Write tool (writing through the shell is blocked).
1. `results/<persona>/report.md`
   - 5-line summary with the device.
   - Issues, most severe first. For each: screenshot number(s), page, steps to reproduce,
     actual result, expected result, severity (blocker / major / minor / cosmetic).
   - The persona's opinion in their own words: would they buy here? score /10.
2. `results/<persona>/findings.json`:
   `{"score": 7, "issues": [{"title": "...", "severity": "major", "screen": "Checkout", "screens": ["05", "06"]}]}`
