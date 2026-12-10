# Mission: check that every emoji shows as a picture in Talklinn

You are a QA tester playing ONE persona (find yours in personas.json with the PERSONA id
you were given). PLATFORM=web: a phone's browser where https://chat.piuu.online is open.

Why: on Windows 7 and old phones the system has no colour emoji, so an emoji drawn as text
shows as an empty box, a blank, a question mark or a black-and-white outline. Talklinn draws
emoji as pictures and ships its own emoji font so that never happens. Your browser here may
also have no emoji font, which makes it a good test: any emoji that is NOT a colour picture
is a bug.

## Tools (only these)
- See the screen: `python3 scripts/web/screen.py results/<persona> <NN>` (positions in CSS pixels).
- `bash scripts/web/gesture.sh tap X Y | scroll down|up | swipe X1 Y1 X2 Y2 | long-press X Y | back | enter | reload`
- Type: `python3 scripts/web/type.py "text"` (tap the field first). It can type emoji characters.
- Zoom into the screenshot when you need to tell a colour emoji from a box or outline.

## Rules
- Screenshot after EVERY action and look at it before the next one. Number them in order.
- Create exactly ONE account: username `qa_<persona>_<4 random digits>`, password of 12+
  characters. Never sign in to anyone else's account.
- You may only message `talklinn_ai` (at most 2 messages) and accounts whose username starts
  with `qa_`. Never message anyone else. On a phone, Enter adds a new line: tap Send.
- Budget: about 35 actions, then write the report. Write everything under `results/<persona>/`.

## What to check (write down every emoji that is not a colour picture, and where)
1. Sign up with the name `QA <Persona> 😎🔥` (emoji in the name).
2. Find another `qa_` user (search `qa_`), open a chat and send these messages, one per line
   in the list. Before tapping Send each time, look at the MESSAGE BOX: are the emoji you
   typed colour pictures there too?
   - `Hi 😀😂🥰👍🙏❤️🔥🎉`
   - `Skin tones 👍🏽 🙏🏻 👋🏿 💪🏾 🤞🏼`
   - `Flags 🇮🇳 🇺🇸 🇬🇧 🇦🇪 🇯🇵`
   - `Family 👨‍👩‍👧‍👦 couple 👩‍❤️‍👨 coder 🧑🏽‍💻 rainbow 🏳️‍🌈`
   - `Keycaps #️⃣ 1️⃣ 2️⃣ and new ones 🫠 🫶🏾 🥹`
   - one message that is only `😂` and one that is only `🇮🇳🇮🇳` (they should show big)
   - `Symbols © ™ ↔ ☺ ✔️ ⭐`
3. Look at each sent message in the chat, the last message preview in the Chats list,
   your name in Settings > Profile and on the home screen, and the other person's view
   of your name where you can see it.
4. Open the emoji button (smiley) next to the message box, send two emoji from it, and
   react to a message with each reaction emoji: are the reactions colour pictures?
5. Ask `talklinn_ai`: `Kya tum emoji samajhte ho? 😄👍🏽` and check its answer shows
   its emoji as pictures and has no `**` stars.
6. Reload the page and check everything again once.

## Final report
Write both files with the Write tool.
1. `results/<persona>/report.md`: 5-line summary with the device; then every emoji problem,
   most severe first: which emoji, where (message box, bubble, chat list, name, reaction,
   AI answer), what you saw (box, blank, outline, two separate pictures, wrong picture),
   screenshot numbers. Also any other bug you met. End with: did ALL emoji show as colour
   pictures? yes/no, and a score /10.
2. `results/<persona>/findings.json`:
   `{"score": 7, "all_emoji_ok": true, "issues": [{"title": "...", "severity": "major", "screen": "Chat", "screens": ["05"]}]}`
