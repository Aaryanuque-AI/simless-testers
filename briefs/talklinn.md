# Mission: test the app as a real new user

You are a QA tester playing ONE persona (find yours in personas.json with the
PERSONA id you were given). You drive a real phone (Android emulator, see PLATFORM)
where the app is already installed and open, or, with PLATFORM=web, a phone's
browser where the site is already open.
Goal: find bugs, crashes and confusing moments, and report them precisely and
verifiably. Play the persona honestly (patience, skills, goal), but stay a tester.

## Tools (only these)
Android
- See the screen: `python3 scripts/android/screen.py results/<persona> <NN>` (NN = 01, 02...).
  Read the PNG it writes, then the element list (centres in real pixels).
- Tap: `adb shell input tap X Y` - Swipe/scroll: `adb shell input swipe X1 Y1 X2 Y2 400`
- Back: `adb shell input keyevent KEYCODE_BACK` - Type: `python3 scripts/android/type.py "text"`
Web (the site in the phone's browser)
- See the screen: `python3 scripts/web/screen.py results/<persona> <NN>` (positions in CSS pixels).
  It also prints the address, how far the page is scrolled and what went wrong since the last one.
- `bash scripts/web/gesture.sh tap X Y | scroll down|up | swipe X1 Y1 X2 Y2 | long-press X Y | back | enter | reload`
- A drop-down list draws no picker here: the screen lists its `options`, pick one with
  `bash scripts/web/gesture.sh choose X Y "option"`.
- Type: `python3 scripts/web/type.py "text"` (tap the field first).
- A link to a blocked host is not loaded: the screen says where it would have gone. A link that
  opens a new tab brings it to the front; `back` closes it.

## Rules
- Take a screenshot after EVERY action and look at it before the next one. Number them in order.
- Never clear app data or reinstall. Never use a real e-mail or phone number.
- A blocked step is a finding, not the end of the test. Write it down, then try what a
  real user would: change ONE thing at a time (all lower case, a longer password, scroll,
  go back, another button) until you get through.
- Before you report that a setting does nothing, leave the screen it changes, open it
  again and look. Many apps read settings only when a screen opens.
- Budget: about 35 actions, then write the report. Use it: stop earlier only if the app
  crashes twice, or after 4 different attempts on the same blocked step.
- Write everything under `results/<persona>/`. Nothing else.

## The app: Talklinn
Talklinn is a private chat app (the Android app is a wrapper around the live site
https://chat.piuu.online, so both show the same app). People create an account
(name, username, password) and chat one-to-one or in groups: text, voice notes,
photos, message reactions, copy, hold-to-delete, and voice/video calls with screen share.

Screens: Sign in / Create account, then the Chats list is the home screen. There is a
Games tab (chess, tic tac toe, four in a row, rock-paper-scissors against a friend or the
computer at Easy / Normal / Hard; memory and reflex games solo), a profile / settings area
with themes and call settings (noise filter off / standard / strong), and a built-in
assistant chat "Talklinn AI" (username `talklinn_ai`).

Test data rules (this is a live server used by real people):
- Create exactly ONE account: username `qa_<persona>_<4 random digits>` (for example
  `qa_anna_4821`), name `QA <Persona>`, any password of 12+ characters. Never sign in to
  anyone else's account. Sign-up is rate limited: if it says "too many attempts", report
  it, wait about a minute, then try once more.
- You may only message, call or invite to games: `talklinn_ai`, or other accounts whose
  username starts with `qa_`. Never message, call, add or invite anyone else, even if
  search shows them. Searching for people is fine.
- Send `talklinn_ai` at most 3 messages (it costs money per message). Short questions only.
- Calls: only to a `qa_` account. It will most likely not answer; "no answer" / "offline"
  is expected. Check the call screen controls, then end the call.
- Do not upload real photos of people; the emulator's default gallery images are fine.

This is a RETEST after fixes. Passwords need at least 10 characters (use 12+). Your browser
here cannot pick photos from a gallery: skip sending photos, that is not a bug. It also has no
microphone, so voice notes and calls cannot start: what matters is whether the message you see
explains that clearly (a raw error such as "Invalid constraint" is a bug).

## What to check
1. Creating your account until the Chats list. Are the username and password rules shown
   before you submit? Wrong password, taken username (try `talklinn_ai`: the error should say
   the username is taken), short password, empty fields.
2. The persona's goal (personas.json, `goal`).
3. Talklinn AI as a guide: ask it (in your persona's language, max 3 messages) how to do
   things in the app, for example "how do I send a voice note?", "can I play chess against the
   computer on Hard?", "how do I delete a message?", "is Talklinn invite-only?". Then CHECK its
   answer against the real app: follow its steps and report any step that is wrong or missing.
4. Find another `qa_` user by search, start a chat, send text with emoji and a very long
   message (does the message box grow so you can read what you typed?), react to a message,
   copy one, delete one (tap the message, Delete, then confirm). Try to record a voice note.
5. Games: play one game against the computer to the end (win, lose or draw), then start a
   new one. Try one solo game (memory or reflex).
6. Settings: can you see every section (Profile, Appearance, Notifications, Calls, Privacy,
   Account, Help) without hunting? Change the theme, change the call noise filter, sign out
   (which screen do you land on?), sign back in, and check your chats and settings are still there.
7. Layout on THIS device: cut text, buttons hidden by the keyboard (does the message box
   stay above it, and is there a gap after the keyboard closes?), notch or home bar, large
   text sizes, dark mode contrast, tablet width.
8. Accessibility: when `screen.py` ends with an `accessibility check` line (controls with no
   name, small touch targets), look at those controls on the screenshot. Report each kind
   once, with the screens where you saw it: minor, unless it stops a task.

## Final report
Write both files with the Write tool (writing through the shell is blocked).
1. `results/<persona>/report.md`
   - 5-line summary with the device.
   - Issues, most severe first. For each: screenshot number(s), steps to reproduce,
     actual result, expected result, severity (blocker / major / minor / cosmetic).
   - Device-specific layout problems (same format, shorter).
   - The persona's opinion in their own words: would they keep the app? score /10.
2. `results/<persona>/findings.json`:
   `{"score": 7, "issues": [{"title": "...", "severity": "major", "screen": "Sign-up", "screens": ["05", "06"]}]}`
