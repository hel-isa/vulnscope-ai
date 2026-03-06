
CREATE TABLE findings (
    id SERIAL PRIMARY KEY,
    source_tool TEXT,
    cve TEXT,
    cwe TEXT,
    severity TEXT,
    status TEXT,
    application TEXT,
    repository TEXT,
    team_owner TEXT,
    first_seen TIMESTAMP,
    last_seen TIMESTAMP
);
