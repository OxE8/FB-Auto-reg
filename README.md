# FB Creator

Modular Facebook account creation tool for Termux / Android / Linux.

## Project Structure

```
fb-creator/
├── config/
│   └── constants.py      # Colors, name pools, device list, BD prefixes
├── core/
│   ├── device.py         # Android device fingerprint via getprop
│   ├── proxy.py          # SOCKS4 proxy loader + pool
│   ├── useragent.py      # 10-variant mobile UA pool generator
│   └── account.py        # FB registration logic (token extract → POST)
├── utils/
│   ├── generator.py      # Password / BD number / temp email generators
│   └── storage.py        # Append results to ~/FB_NEW/Fb_Creat.txt
├── ui/
│   ├── banner.py         # ASCII logo, clear, divider
│   └── menu.py           # Interactive menu + full create flow
├── main.py               # Entry point
└── requirements.txt
```

## Install

```bash
git clone --depth=1 https://github.com/OxE8/FB-Auto-reg
cd FB-Auto-reg
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Output

Results are saved to:
- **Android / Termux:** `/sdcard/FB_NEW/Fb_Creat.txt`
- **Linux / PC:** `~/FB_NEW/Fb_Creat.txt`

Format: `uid|password|cookies`
