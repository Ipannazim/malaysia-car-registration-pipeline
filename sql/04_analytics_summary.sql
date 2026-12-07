USE CarRegistration;
GO

IF OBJECT_ID('analytics.monthly_registrations', 'U') IS NOT NULL
    DROP TABLE analytics.monthly_registrations;
GO

SELECT
    DATEFROMPARTS(YEAR(registration_date), MONTH(registration_date), 1) AS month_start,
    state,
    fuel,
    COUNT(*) AS registrations
INTO analytics.monthly_registrations
FROM clean.car_registrations
GROUP BY DATEFROMPARTS(YEAR(registration_date), MONTH(registration_date), 1), state, fuel;
GO