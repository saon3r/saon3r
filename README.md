![saon3r](./assets/banner.png)

**Cybersecurity & Applied AI.** I build local-first detection engines, LLM security scanners, and automated evaluation tooling — focused on interpretable models, adversarial robustness, and low-overhead defenses.

## Selected Work

<!-- releases:start -->
| Project | Stack | Focus | Release |
| :--- | :--- | :--- | :--- |
| **[sentinel](https://github.com/saon3r/sentinel)** | `Python · SARIF` | Local-first authentication anomaly detection & forensics (`k-NN MAD`, `EWMA`, `ensemble`, syslog/JSONL/CSV) | [`v1.0.0`](https://github.com/saon3r/sentinel/releases/tag/v1.0.0) |
| **[promptshield](https://github.com/saon3r/promptshield)** | `TypeScript · SARIF` | LLM prompt-injection, Unicode/Base64 deobfuscation, markdown exfiltration & secret egress scanner (`3.8 µs/prompt`) | [`v1.0.0`](https://github.com/saon3r/promptshield/releases/tag/v1.0.0) |
| **[traceval](https://github.com/saon3r/traceval)** | `Python` | Deterministic LLM evaluation, safety assertions, and CI regression gating with PR diff reports | [`v1.0.0`](https://github.com/saon3r/traceval/releases/tag/v1.0.0) |
| **[ratelimit-edge](https://github.com/saon3r/ratelimit-edge)** | `TypeScript · Lua` | High-throughput API abuse & brute-force mitigation (GCRA, Token Bucket, Sliding Window, atomic Redis Lua) | [`v1.0.0`](https://github.com/saon3r/ratelimit-edge/releases/tag/v1.0.0) |
<!-- releases:end -->

## Featured Case Study — [Sentinel](https://github.com/saon3r/sentinel)

Authentication logs often mask distributed password spraying behind normal aggregate volume. Sentinel scores each UTC hour locally with zero third-party dependencies using MAD-scaled nearest neighbors and EWMA drift, decomposing every alert into per-feature contributions (`events`, `failure_rate`, `sources`, `burst_ratio`) and exporting directly to **SARIF 2.1.0**.

<p>
<a href="https://github.com/saon3r/sentinel/blob/main/docs/architecture.md">
  <picture>
    <source media="(max-width: 899px)" srcset="https://raw.githubusercontent.com/saon3r/saon3r/main/assets/sentinel-small.svg">
    <img width="100%" src="./assets/sentinel.svg" alt="Synthetic login activity over 24 hours. Distinct sources spike at 15:00 UTC while the number of attempts stays close to the usual afternoon volume.">
  </picture>
</a>
</p>

**Why Sentinel flagged 15:00 UTC:** Total login volume stayed flat (`94` at 13:00 → `91` at 15:00), while distinct authenticating sources tripled (`21` → `63`). Decomposing the score surfaces `sources` immediately as the primary driver without sending raw logs off-host.

## Focus Areas

- **Detection Engineering & Behavioral ML** — Interpretable anomaly scoring, low-false-positive baselines, OpenSSH/syslog forensics, and SARIF-native CI/SIEM integration.
- **LLM & AI Security** — Prompt-injection defense, Unicode/homoglyph/Base64 deobfuscation, data-exfiltration detection, secret redaction, and deterministic eval regression gates.
- **Application Security & Abuse Defense** — High-throughput edge rate limiting (GCRA, Token Bucket, Sliding Window), atomic Redis Lua enforcement, and defense-in-depth primitives.
- **Core Stack** — Python 3.11+, TypeScript (strict), Linux/OpenSSH telemetry, Redis Lua, GitHub Actions CI/CD, SARIF 2.1.0.

---

Open to opportunities in **Cybersecurity**, **Detection Engineering**, and **Applied AI / AI Security**.
