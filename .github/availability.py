"""Read private iCal feeds, publish only the taken dates. Self-check: python availability.py --test"""
import json, os, re, sys, urllib.request
from datetime import date, datetime, timedelta, timezone

FEEDS = ("AIRBNB_ICAL", "BOOKING_ICAL", "SMOOBU_ICAL")
OUT = "availability.json"


def day(value):
    # ponytail: takes the date as written; a feed using UTC times near midnight would need timezone handling
    return date(int(value[:4]), int(value[4:6]), int(value[6:8]))


def taken(ics):
    """[start, end) pairs, where end is the check-out day."""
    if "BEGIN:VCALENDAR" not in ics:
        raise ValueError("not a calendar")
    ics = re.sub(r"\r?\n[ \t]", "", ics)
    for event in re.findall(r"BEGIN:VEVENT(.*?)END:VEVENT", ics, re.S):
        if re.search(r"^STATUS:CANCELLED", event, re.M):
            continue
        start = day(re.search(r"^DTSTART[^:\n]*:(\d{8})", event, re.M)[1])
        end = re.search(r"^DTEND[^:\n]*:(\d{8})", event, re.M)
        yield start, max(day(end[1]) if end else start, start + timedelta(1))


def merge(ranges, today):
    out = []
    for start, end in sorted(ranges):
        if end <= today:
            continue
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return [[a.isoformat(), b.isoformat()] for a, b in out]


def main():
    urls = {n: os.environ.get(n, "").strip() for n in FEEDS}
    urls = {n: u for n, u in urls.items() if u}
    if not urls:
        print("No calendar links saved yet, nothing to do.")
        return
    ranges = []
    for name, url in urls.items():
        # Any failure stops the run and keeps the last good file: a missing feed must never look like free dates.
        # Only the feed's name is printed, never its link or contents.
        try:
            if not url.startswith("https://"):
                raise ValueError("link must start with https://")
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (calendar sync)"})
            with urllib.request.urlopen(req, timeout=30) as r:
                ranges += taken(r.read().decode("utf-8", "replace"))
        except Exception as e:
            sys.exit(f"{name} could not be read ({type(e).__name__} {getattr(e, 'code', '')}). Calendar left unchanged.")
    now = datetime.now(timezone.utc)
    new = {"updated": now.date().isoformat(), "taken": merge(ranges, now.date())}
    try:
        old = json.load(open(OUT))
    except FileNotFoundError:
        old = None
    if new != old:  # so at most one commit a day unless bookings change
        json.dump(new, open(OUT, "w"))
    print(f"{len(urls)} feed(s) read, {len(new['taken'])} taken period(s).")


def test():
    ev = "BEGIN:VEVENT\r\nDTSTART;VALUE=DATE:{}\r\nDTEND;VALUE=DATE:{}\r\n{}END:VEVENT\r\n"
    cal = lambda *e: "BEGIN:VCALENDAR\r\n" + "".join(ev.format(*x) for x in e) + "END:VCALENDAR"
    run = lambda ics: merge(taken(ics), date(2027, 1, 10))
    assert run(cal(("20270112", "20270114", "SUMMARY:Jane Doe\r\n"))) == [["2027-01-12", "2027-01-14"]]
    assert run(cal(("20270114", "20270116", ""), ("20270112", "20270114", ""))) == [["2027-01-12", "2027-01-16"]]
    assert run(cal(("20270101", "20270110", ""))) == []  # already left
    assert run(cal(("20270112", "20270114", "STATUS:CANCELLED\r\n"))) == []
    assert run("BEGIN:VCALENDAR\nBEGIN:VEVENT\nDTSTART:20270112T1\n 50000Z\nEND:VEVENT\n") == [["2027-01-12", "2027-01-13"]]
    try:
        run("<html>login</html>")
    except ValueError:
        print("ok")
    else:
        raise AssertionError("a web page was accepted as a calendar")


test() if "--test" in sys.argv else main()
