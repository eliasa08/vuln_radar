# VulnRadar

A vulnerability prioritization tool focused on actively exploited threats, combining data from the [CISA KEV](https://cisa.gov) catalog and [FIRST EPSS](https://first.org).

## Quick Start

### Linux / macOS
Run the automated setup script:
```bash
./run.sh
```

### Windows (Manual Execution)
1. Fetch and process the vulnerability data:
   ```bash
   python radar.py
   ```
2. Start the local web server for the dashboard:
   ```bash
   python -m http.server 8000 --bind 127.0.0.1 -d web
   ```
   *(Open `http://127.0.0.1:8000` in your browser to view the dashboard)*

## Product Inventory Check (Matcher)

To cross-reference your product list against the compiled vulnerability data, run:
```bash
go run matcher/main.go web/data.json inventory.txt
```
## Contact
# Contact with creator : eliasadam12@outlook.com