![saon3r — a rooftop cat watching the city under a blue moon](./assets/night.png)

I build **offline security tools** in Python. I’m exploring how small models can explain the patterns they flag.

<p>
<a href="https://github.com/saon3r/sentinel">
  <picture>
    <source media="(max-width: 899px)" srcset="https://raw.githubusercontent.com/saon3r/saon3r/main/assets/sentinel-small.svg">
    <img width="100%" src="./assets/sentinel.svg" alt="Sentinel — find unusual hours in login logs. The synthetic demo highlights a 43.4% failure rate at 03:00 UTC and 63 distinct sources at 15:00 UTC.">
  </picture>
</a>
</p>

<!-- releases:start -->
**[Try the demo](https://github.com/saon3r/sentinel#try-it-in-a-minute)** · [How it works](https://github.com/saon3r/sentinel#how-scoring-works) · [Release v0.1.0](https://github.com/saon3r/sentinel/releases/tag/v0.1.0)
<!-- releases:end -->

<details>
<summary><strong>Why did Sentinel flag 15:00 when 13:00 was busier?</strong></summary>

The busiest hour had 94 logins from 21 sources. Two hours later, 91 logins came from **63 sources**. The volume looked ordinary, but the number of sources had tripled.

Sentinel compares each hour with five similar hours from the previous week. In this synthetic example, the number of sources explained most of the difference at 15:00. At 03:00, the failure rate did.

Run the same example locally with Python 3.11 or later.

```sh
git clone https://github.com/saon3r/sentinel.git
cd sentinel
python sentinel.py --demo --top 2
```

</details>
