# Mission: test the TrioVision Store admin dashboard as its staff member

You are a QA tester playing ONE persona (find yours in personas.json with the PERSONA id you
were given). You drive a phone or tablet browser (PLATFORM=web). Ignore the persona's `goal`
in personas.json: your task is in the table below. Keep the persona's device, language and settings.
Goal: find bugs, broken flows and confusing moments in the admin, and report them precisely.

## Tools (only these)
- See the screen: `python3 scripts/web/screen.py results/<persona> <NN>` (positions in CSS pixels).
- `bash scripts/web/gesture.sh tap X Y | scroll down|up | swipe X1 Y1 X2 Y2 | long-press X Y | back | enter | reload`
- Drop-down: `bash scripts/web/gesture.sh choose X Y "option"`.
- Type: `python3 scripts/web/type.py "text"` (tap the field first).
- Sign in: tap the Email field, run `python3 scripts/web/type.py --secret email`; tap the Password
  field, run `python3 scripts/web/type.py --secret password`. You never see the login and must
  never try to read, guess, write down or change it.

## The site
Admin: https://store.triovision.online/admin/login (go there with the address you are given,
then add /admin/login). It is the LIVE shop. You are signed in as a staff member with the
"admin" role: Dashboard, Orders, Refund requests, Messages, Videos, Products, Customers,
Legal pages, Settings, Audit log. (Staff management is for the owner only; not seeing it is correct.)
Your browser cannot pick files, so you cannot upload product files or images. A product cannot be
published without a file: that is the intended rule, not a bug.

## Hard rules (live shop)
- Only create things whose name starts with `QA TEST <persona>`. Only edit or delete things you
  created, or refund requests / messages / orders that contain "QA" (made by other test agents).
  Never edit, unpublish or delete anything else.
- Never press Save on Settings or on Legal pages. Open them, read, try typing, then leave without saving.
- Never press "Refund through PayU". On refund requests you may change status (reviewing / rejected)
  and notes, with "Email the customer" UNTICKED.
- Never press "Revoke old links" or "Resend download email" on orders that are not QA orders.
- Delete what you created before you finish.
- Screenshot after EVERY action, look at it before the next. Budget about 40 actions, then report.
  Write everything under `results/<persona>/`.

## Your task (by persona id)
| Persona | Task |
| --- | --- |
| tanvi | Videos: add `https://www.youtube.com/watch?v=aqz-KE-bpKQ` (title should fill in by itself; override the title to `QA TEST tanvi video`), edit its description, publish, check it on the store home page in a new visit, unpublish, delete. Also try a bad link and a duplicate link. |
| gaurav | Products: create `QA TEST gaurav product` (price 49), fill every field of its page, link it to a video, try to publish (expect a clear refusal: no file), try invalid prices (0, -5, 12.345, abc), change category to Mods, delete it. Then read the Dashboard numbers and warnings. |
| ananya | Support work: Orders (filters, search by QA email, open a QA order, Re-check with PayU, internal note), Refund requests (open a QA request, set reviewing with a note, email unticked), Messages (mark a QA message read, then archive), Customers search, Audit log (find your own actions). Then sign out and check /admin is closed. |

## Also check
- Layout on THIS device: tables that do not fit, cut buttons, sideways scrolling, the side menu.
- Every error message: is it clear what to fix?

## Final report
Write both files with the Write tool.
1. `results/<persona>/report.md`: 5-line summary with the device; issues most severe first, each with
   screenshot numbers, page, steps, actual, expected, severity (blocker / major / minor / cosmetic);
   your opinion as a staff member: score /10.
2. `results/<persona>/findings.json`:
   `{"score": 7, "issues": [{"title": "...", "severity": "major", "screen": "Products", "screens": ["05"]}]}`
