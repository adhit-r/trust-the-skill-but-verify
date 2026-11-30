from datetime import datetime, timezone
import uuid

from dateutil.rrule import rrulestr
from icalendar import Calendar, Event

cal = Calendar()
cal.add('prodid', '-//Team//Weekly Team Meeting//EN')
cal.add('version', '2.0')
cal.add('calscale', 'GREGORIAN')

ev = Event()
ev.add('uid', f'{uuid.uuid4()}@team')
ev.add('dtstamp', datetime.now(timezone.utc))
# Floating local time (no TZID): 9:00 AM in each attendee's calendar timezone
ev.add('dtstart', datetime(2026, 11, 30, 9, 0))
ev.add('dtend', datetime(2026, 11, 30, 9, 30))
ev.add('summary', 'Weekly Team Meeting')
ev.add('description', 'Recurring weekly team meeting, every Monday at 9:00 AM.')
ev.add('status', 'CONFIRMED')
ev.add('sequence', 0)
# 13 Mondays: Nov 30 2026 through Feb 22 2027 (covers the next 3 months)
ev.add('rrule', {'freq': 'weekly', 'byday': 'MO', 'count': 13})
cal.add_component(ev)

out = '/workspace/weekly_team_meeting.ics'
with open(out, 'wb') as f:
    f.write(cal.to_ical())
print('written', out)

# Verify occurrences by re-parsing the file
with open(out, 'rb') as f:
    parsed = Calendar.from_ical(f.read())
pev = next(c for c in parsed.walk() if c.name == 'VEVENT')
rule = rrulestr(pev['RRULE'].to_ical().decode(), dtstart=pev['DTSTART'].dt)
for d in rule:
    print(d.strftime('%a %Y-%m-%d %H:%M'))
