# IST Market Session Clock

A small open-source tool for traders in India. It shows major global market
sessions converted to Indian Standard Time (IST), so you can see at a glance
whether London or New York is open without doing timezone maths.

## Sessions included
- Tokyo
- London
- New York

Session times shift with daylight saving in the US and Europe. This tool uses
Python's timezone database, so conversions stay correct through DST changes.

## Usage
```bash
python3 session_clock.py
```

## License
MIT
