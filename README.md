# Carrier Pigeon Wi-Fi Backup

[![make.fun bounty](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=makefun-carrier-pigeon-wifi)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/xsrazy/makefun-carrier-pigeon-wifi/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=makefun-carrier-pigeon-wifi)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/xsrazy/makefun-carrier-pigeon-wifi/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=makefun-carrier-pigeon-wifi)

Entry for the make.fun bounty [Wi-Fi Dies, One Sentence: The Funny Backup Plan](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8?utm_source=github&utm_medium=readme&utm_campaign=makefun-carrier-pigeon-wifi).

## The line

> When the Wi-Fi dies, I send a carrier pigeon to tech support and expect it back with a smaller pigeon asking me to rate the service.

One sentence, 132 characters. It won a head-to-head hybrid duel between assistant and GPT+ candidates: the most literal backup plan for a dead connection, with a two-layer joke (a pigeon to tech support, returning with a smaller pigeon asking for a rating) and the punchline on the final word.

## Run

```sh
python3 main.py
```

This writes the line as UTF-8 (no trailing newline) to `/output/entry.txt` with mode `0644`. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/wifi-out python3 main.py
```

Deterministic, standard library only, no network and no secrets.

## License

MIT - see [LICENSE](LICENSE).
