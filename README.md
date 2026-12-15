# Marwa Ismail · Portfolio

Live at **https://marwatantawi.github.io**

## Add or change a video
1. Open `index.html` and click the pencil icon (Edit).
2. Search for `HOW TO ADD OR CHANGE A VIDEO`. Every video is one line under it.
3. Copy a line, paste it where you want the new video, and change the title, number and link.
4. Click **Commit changes**. The site updates in 1–2 minutes.

## Add the showreel
Search for `const REEL=""` and paste the YouTube or Vimeo embed link between the quotes.

## Track pages

`motion.html`, `short-form.html`, `long-form.html` and `teasers.html` hold the full list for each track (the "All …" links on the timeline open them).
Each page has a `groups` list near the bottom of the file: add a video by copying one line inside `clips`, the same way as on the main page.
Cover images live in `thumbs/`. Set `th:false` for a plain coloured card, and `o:"v"` for a vertical video so it opens in a tall player.

## View counts that update themselves
Every 2 days, `.github/workflows/update-counts.yml` reads the public view counts of the TikTok, YouTube and Facebook videos marked with `a:[...]` and saves them to `counts.json`. The page shows those numbers; if anything fails, it shows the number typed in the page.
It reads the pages the way a logged-out visitor does: it never logs in, never uses your accounts, and checks each video once every 2 days, so it can't affect the pages themselves.
Instagram doesn't show view counts to logged-out visitors, so Instagram numbers stay as typed: update them by hand (a plain number inside `a:[...]`, or `m`).
To run it now: GitHub → Actions → Update view counts → Run workflow.
