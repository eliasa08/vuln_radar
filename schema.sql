CREATE TABLE vulns (
    cve        TEXT PRIMARY KEY,
    vendor     TEXT NOT NULL,
    product    TEXT NOT NULL,
    name       TEXT NOT NULL,
    added      TEXT NOT NULL,
    ransomware INTEGER NOT NULL,
    epss       REAL
);
-- Προτεραιότητα 0-100: 70 από την πιθανότητα EPSS, 30 από χρήση σε ransomware
CREATE VIEW ranked AS
SELECT *, CAST(ROUND(COALESCE(epss, 0) * 70 + ransomware * 30) AS INTEGER) AS score
FROM vulns;
