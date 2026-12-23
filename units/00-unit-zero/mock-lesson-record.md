---
unit: mock
lesson: mock
title: Bloom filters
dates: [2026-12-23]
hours: 1
status: partial       # done | partial
---
<!-- Mock lesson record from Unit 0, used to design the wrap-lesson template. -->

## Covered

1. **Problem:** username availability on every keystroke for 1B users. Database lookup costs 1–5 ms; a few hundred MB of RAM is available on each app server.
2. **Attempt: cache by prefix.** Cache all usernames sharing the first 3 typed characters. About 17,500 prefixes, so about 57,000 names per prefix on average, but popular prefixes ("joh", "mar") are far larger (hook to hot spots, unit 5). A reset means a cache miss.
3. **Estimation: every name in memory.** 1B × 12 bytes ≈ 12 GB, about 30 GB with hash-set overhead, against about 300 MB: roughly 100× too big. Corrected: an ASCII character is 1 byte in UTF-8.
4. **Which mistake is acceptable?** False "taken" or false "available"? Student first picked false "available" (the database's unique constraint catches it at signup). Resolved: you can't tell *which* "available" answers are wrong, so every one would need a database check. False "taken" can be labeled "maybe" and checked only when it comes up. Rule: pick the error you can detect and fix cheaply.
5. **Student's key idea:** store a lossy summary of every name (truncated prefixes), and correctly saw it produces false "taken" errors. Named as the core idea of a Bloom filter.
6. **Bloom filter:** a bit array plus k hash functions; adding a name sets k bits. Checking: any bit 0 means definitely available; all bits 1 means maybe taken, so check the database.
7. **Memory tradeoff:** about 10 bits per name gives about 1% false maybes. 1B names ≈ 1.25 GB, 25× smaller than the hash set. At 300 MB (about 2.4 bits per name), about 1 in 3 checks says "maybe."
8. **Building and updating:** build by scanning all names once (at startup or offline); set bits on each signup; bits are never cleared, so freed names stay "maybe." *Teacher answered this directly; it should have been turned back to the student.*

## Understanding

- How a Bloom filter check works: **solid** (explained back unprompted)
- Why it never says "available" for a taken name: **solid**
- Choosing the error direction you can detect cheaply: **shaky** (first picked the other direction; understood after explanation)
- Memory vs. false-positive tradeoff: **shaky** (direction understood; the bits-per-name math was explained, not practiced)
- Back-of-the-envelope estimation (bytes, MB): **shaky** (method right; unit facts corrected)
- Building and keeping the filter current: **not assessed** (answered by the teacher)

## Parked questions

- Drill, not attempted: 10 app servers each with their own filter. "skyler" signs up on server 3; one second later it's checked on server 7. What happens, and how would you fix it? Needs load balancing (unit 4).

## Case studies

- Cassandra and RocksDB keep a Bloom filter per data file so reads skip files that can't contain a key. **Mentioned from memory, no source.** In a real lesson this needs a checked link (D28).

## Diagrams

- None saved (the chat sketch was Mermaid, which didn't render in the terminal).
