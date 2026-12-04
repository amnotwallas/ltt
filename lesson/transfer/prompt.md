SIN PISTAS · Retry Window

You receive a list of events as (timestamp, source) pairs. Timestamps are
integer seconds in nondecreasing order. Different events may share a timestamp.

Return the index of the first event whose source also appeared in an earlier
event no more than window seconds before it. Return None if no event qualifies.
The window is a nonnegative integer and includes both endpoints.

[(1, "api"), (4, "db"), (6, "api")], window=5 -> 2
[(1, "api"), (4, "db"), (6, "api")], window=4 -> None

Aim for O(n) time. Explain what information you kept from previous events
and why it is enough.
