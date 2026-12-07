# Trail Cam Insights

Find out when deer actually move past your trail cameras, and whether you could have shot them.

Point it at a folder of trail cam photos and videos. It reads when each one was taken and checks every deer visit against legal shooting light at your stand. It also pulls the wind for that hour and shows whether deer favor certain winds or you're just seeing your prevailing wind.

> **It's one HTML file. There's nothing to install, no account, and your photos never leave your computer.**
> The only thing it sends over the internet is your stand location and the date range, to look up wind history.

![Dashboard](docs/dashboard.png)

## Quick start

1. **Use it online:** https://bsonnek.github.io/Trailcam-Insights/
   **Or download it:** click **⬇ Download for offline use** at the top of the online app, or open [`docs/TrailCam-Insights.html`](docs/TrailCam-Insights.html) here and click GitHub's **Download raw file** button. The downloaded file works offline except for wind data.
2. Open it in Chrome or Edge.
3. Enter your stand location. You can paste `lat, lon` straight from Google Maps.
4. Click **Choose folder…** and pick your trail cam folder.
5. For each camera, click which direction your stand is from it (e.g. stand is **SE** of the camera).

Your settings and stand directions are remembered in your browser for next time.

## ⚠ Prep your photos first (important)

Your results are only as good as the photos in the folder.

1. **Keep only the deer you'd shoot.** Every photo is counted as a deer visit. Delete empty frames, raccoons, turkeys and people. If you're only after bucks, remove the does and fawns too (or put them in their own folder).
2. **Thin out bedded or lingering deer.** A deer bedded in front of the camera can fire off 50 photos in one night. Keep 2 or 3 from that stretch, or it will look like the busiest time of the season.
3. **Or raise "Burst (min)".** Photos from the same camera that are each within that many minutes of the last are counted as one visit. The default is 5. Try 15–30 if your camera fires a lot, but too high will merge separate deer into one visit.
4. **Check your camera clock.** Many cameras don't switch for daylight saving time.

## What it shows

| View | What it answers |
|---|---|
| **Visits by hour** | When are deer on camera, split into daylight, legal low light and dark? |
| **Minutes from sunrise / sunset** | How close to legal light do they show up? Stays accurate as days get shorter. |
| **Month × hour grid** | How the pattern shifts through the season. |
| **Which winds bring deer here?** | Do deer favor certain winds, or does it just look that way because the wind usually blows from there? |
| **Wind speed** | Do deer move more on calm days, steady 10–15 mph days, or windy days? Visits per 10 hours at each speed, corrected for how often that speed blew. |
| **Best bet** | For one camera: which winds keep your scent off the spot from your stand, and which of those deer also favor. |
| **Your scent** (filter + table column) | For each visit, was the wind carrying your scent away from the spot, across it, or onto it? |
| **Visits you could have hunted** | Every huntable visit. Click a row to see its photos and videos. |

### Colors

- 🟩 **Daylight** — legal to shoot
- 🟨 **Low light** — legal, the first and last minutes of shooting light
- ⬜ **Dark** — not legal

## How it works

**Timestamps.** For photos it uses the time the camera wrote into the photo (EXIF). For videos it uses the recording time stored in the MP4/MOV file. If those are missing, it uses a date in the file name, then the file's modified date. The header shows how many files used each method.

**Visits.** Photos and videos from the same camera within a few minutes of each other count as one visit (the "burst" setting, 5 minutes by default). Otherwise one deer that triggers 8 shots counts 8 times.

**Cameras.** Each folder of photos is treated as one camera. Organize files like this:

```
Trail Cams/
  North-Ridge/   IMG_0001.JPG ...
  Creek-Crossing/ ...
```

You can select the top folder, a year folder, or a single camera folder.

**Shooting light.** It calculates sunrise and sunset for each date at your location. The default legal window is 30 min before sunrise to 30 min after sunset (Minnesota's rule). Set the minutes to match your state's rule, or switch to fixed clock hours.

**Wind.** It fetches hourly wind history from [Open-Meteo](https://open-meteo.com) (free, no key) for your location, then uses the wind at the nearest hour for each visit. This is the only part that needs internet.

**Your scent** uses where your stand is relative to the camera, not which way the camera points or which way deer travel. Deer can walk past from any direction; what matters is whether the wind carries your scent onto the spot they walk past.

- **Scent toward deer** (wind within 60° of blowing from your stand to the camera): your scent drifts onto the spot.
- **Scent away** (wind within 60° of blowing from the camera to your stand): your scent stays behind you.
- **Crosswind**: everything in between.
- **Calm**: under 3 mph. Light wind swirls, so it isn't scored.

**"Which winds bring deer here?"** compares how often each wind direction blew on the days the camera was out with how often it blew when deer showed up. To tell a real preference from chance, it reruns your visits 2,000 times with random winds drawn from the actual wind history. It won't give a verdict on fewer than 20 visits.

## Known limits

- **Camera clocks.** Many trail cams don't adjust for daylight saving time and drift over a season. Check one photo against a time you know.
- **Deer only.** It can't tell what's in a photo. See [Prep your photos first](#-prep-your-photos-first-important).
- **Modeled wind.** The wind data covers a ~9 km grid square at 10 m height. Ridges, timber and thermals at your stand will differ.
- **Time zone.** It assumes your computer is in the same time zone as your cameras.
- **Browsers.** Folder picking works in Chrome, Edge and Firefox on desktop. Phones are hit-or-miss.

## Disclaimer

- **Check the regs.** Shooting times are estimates from sunrise/sunset math and your settings. Legal shooting hours are set by your state (in Minnesota, the [DNR hunting regulations](https://www.dnr.state.mn.us/regulations/hunting/index.html)) and can differ by season, zone and weapon. You're responsible for knowing and following them.
- **As-is.** Trail Cam Insights is provided as-is, with no warranty, under the [MIT license](LICENSE). Use your own judgment in the field.

## Feedback wanted

This started as one hunter's side project. Ideas, bugs and "it didn't read my camera's files" reports are all welcome in [Issues](https://github.com/bsonnek/Trailcam-Insights/issues). If your camera brand's timestamps don't read correctly, tell us the brand and model.

Ideas on the list:
- Automatic deer / buck / doe detection
- Moon phase, temperature and barometric pressure
- A separate stand location from the camera location
- Export to CSV

## Development

Edit `src/app.html` (readable source), then run:

```
python build.py
```

This writes `docs/index.html` (what GitHub Pages serves) and `docs/TrailCam-Insights.html` (the download copy), both with Chart.js embedded so it works offline. No other dependencies.

## Support the project

Trail Cam Insights is free. If it helped you put a deer on the ground, or you'd like to see more features, you can leave a tip on [Ko-fi](https://ko-fi.com/bsonnek) (card, Apple Pay, or PayPal, no account needed) or through [GitHub Sponsors](https://github.com/sponsors/bsonnek). Tips help cover the AI tools used to build it. They're optional, don't unlock anything (every feature stays free), and aren't tax-deductible. Bug reports and camera feedback help just as much.

## Credits and license

- MIT licensed — see [LICENSE](LICENSE).
- Charts by [Chart.js](https://www.chartjs.org) (MIT, see `vendor/chart.js-LICENSE.md`).
- Wind data by [Open-Meteo](https://open-meteo.com) (CC BY 4.0).
- Sunrise/sunset uses NOAA's solar position equations.
