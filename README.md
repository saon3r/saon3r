![saon3r](./assets/banner.png)

I build interpretable **machine learning models for cybersecurity**.

## [Sentinel](https://github.com/saon3r/sentinel)

I built Sentinel to spot unusual login activity without sending logs off the device. It compares each hour with its five closest historical matches and explains what drove the anomaly score.

<p>
<a href="https://github.com/saon3r/sentinel#how-scoring-works">
  <picture>
    <source media="(max-width: 899px)" srcset="https://raw.githubusercontent.com/saon3r/saon3r/main/assets/sentinel-small.svg">
    <img width="100%" src="./assets/sentinel.svg" alt="Synthetic login activity over 24 hours. Distinct sources spike at 15:00 UTC while the number of attempts stays close to the usual afternoon volume.">
  </picture>
</a>
</p>

**Why did Sentinel flag 15:00?** In the synthetic demo, login attempts dipped from 94 at 13:00 to 91 at 15:00. Over the same two hours, the number of distinct sources tripled from 21 to 63. That shift produced the highest anomaly score of the day.

<!-- releases:start -->
**[Try the demo](https://github.com/saon3r/sentinel#try-it-in-a-minute)** · [How it works](https://github.com/saon3r/sentinel#how-scoring-works) · [Release v0.1.0](https://github.com/saon3r/sentinel/releases/tag/v0.1.0)
<!-- releases:end -->
