# Rise

One installable growth app for going from Director to VP of Global Support Operations.

- `/` VP Path: 12-month roadmap, initiatives, meeting questions (Ask), hot-seat practice, skills and learning
- `/lead/` Leader Lab: business-leader lessons and drills (from the leader-lab repo)
- `/speak/` Speak Up: speaking confidence drills (from the speak-up repo)

Live: https://sharanuvl1-png.github.io/rise/ . Data stays on the phone in localStorage (`vppath`, `leaderlab.v1`, `speakup.v1`); these keys are shared with the old Leader Lab and Speak Up apps because they're on the same github.io site.

Change requests: "Request a change" on the Today screen opens an issue labelled `app-request`. When shipping changes, bump `CACHE` in `sw.js`.

Pages: served from branch `claude/project-thread-rlaoni`, root.
