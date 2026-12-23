# Lab environment notes

Side notes for when labs get built. Not decisions.

- **Shrinking the hardware works for some failures, not all.** Capping CPU and memory shows queueing and saturation well. Real network partitions and multi-machine coordination don't scale down well.
- **Docker on macOS runs inside a VM**, so timings are noisy. Compare relative numbers (before vs. after an index), not absolute ones.
- **For injecting latency, Toxiproxy is easier than `tc`**, which needs extra container privileges.
