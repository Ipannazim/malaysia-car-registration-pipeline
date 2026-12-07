USE CarRegistration;
GO

IF OBJECT_ID('clean.car_registrations', 'U') IS NOT NULL
    DROP TABLE clean.car_registrations;
GO

SELECT
    CAST(date_reg AS DATE) AS registration_date,
    CAST(ISNULL(UPPER(LTRIM(RTRIM(state))),  'UNKNOWN') AS VARCHAR(50))  AS state,
    CAST(ISNULL(UPPER(LTRIM(RTRIM([type]))), 'UNKNOWN') AS VARCHAR(50))  AS body_type,
    CAST(ISNULL(UPPER(LTRIM(RTRIM(maker))),  'UNKNOWN') AS VARCHAR(100)) AS maker,
    CAST(ISNULL(UPPER(LTRIM(RTRIM(model))),  'UNKNOWN') AS VARCHAR(100)) AS model,
    CAST(ISNULL(UPPER(LTRIM(RTRIM(colour))), 'UNKNOWN') AS VARCHAR(50))  AS colour,
    CAST(ISNULL(UPPER(LTRIM(RTRIM(fuel))),   'UNKNOWN') AS VARCHAR(50))  AS fuel,
    source_file
INTO clean.car_registrations
FROM raw.car_registrations
WHERE date_reg IS NOT NULL;
GO