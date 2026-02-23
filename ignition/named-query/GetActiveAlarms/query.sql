SELECT 
    e.eventid,
    e.source,
    e.priority,
    e.eventtype, 
    COALESCE(
        d.floatvalue::text,
        d.intvalue::text,
        d.strvalue
    ) AS event_value,
    e.eventtime
FROM alarm_events e
JOIN alarm_event_data d 
    ON e.id = d.id
ORDER BY e.eventtime DESC;
	