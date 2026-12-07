USE CarRegistration;
GO

IF OBJECT_ID('analytics.fact_registration', 'U') IS NOT NULL DROP TABLE analytics.fact_registration;
IF OBJECT_ID('analytics.dim_date', 'U')          IS NOT NULL DROP TABLE analytics.dim_date;
IF OBJECT_ID('analytics.dim_state', 'U')         IS NOT NULL DROP TABLE analytics.dim_state;
IF OBJECT_ID('analytics.dim_vehicle', 'U')       IS NOT NULL DROP TABLE analytics.dim_vehicle;
GO

-- Date dimension: one row for every day in the data
DECLARE @start DATE = (SELECT MIN(registration_date) FROM clean.car_registrations);
DECLARE @end   DATE = (SELECT MAX(registration_date) FROM clean.car_registrations);

WITH dates AS (
    SELECT @start AS d
    UNION ALL
    SELECT DATEADD(DAY, 1, d) FROM dates WHERE d < @end
)
SELECT
    YEAR(d) * 10000 + MONTH(d) * 100 + DAY(d) AS date_key,
    d                  AS full_date,
    YEAR(d)            AS [year],
    MONTH(d)           AS [month],
    DATENAME(MONTH, d) AS month_name
INTO analytics.dim_date
FROM dates
OPTION (MAXRECURSION 0);
GO

-- State dimension
SELECT ROW_NUMBER() OVER (ORDER BY state) AS state_key, state
INTO analytics.dim_state
FROM (SELECT DISTINCT state FROM clean.car_registrations) s;
GO

-- Vehicle dimension
SELECT ROW_NUMBER() OVER (ORDER BY maker, model, body_type, fuel, colour) AS vehicle_key,
       maker, model, body_type, fuel, colour
INTO analytics.dim_vehicle
FROM (SELECT DISTINCT maker, model, body_type, fuel, colour FROM clean.car_registrations) v;
GO

-- Fact table: one row = one registration
SELECT
    YEAR(c.registration_date) * 10000 + MONTH(c.registration_date) * 100 + DAY(c.registration_date) AS date_key,
    s.state_key,
    v.vehicle_key
INTO analytics.fact_registration
FROM clean.car_registrations c
JOIN analytics.dim_state s   ON s.state = c.state
JOIN analytics.dim_vehicle v ON v.maker = c.maker AND v.model = c.model
                            AND v.body_type = c.body_type AND v.fuel = c.fuel
                            AND v.colour = c.colour;
GO