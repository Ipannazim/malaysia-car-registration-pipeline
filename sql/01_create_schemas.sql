IF DB_ID('CarRegistration') IS NULL
    CREATE DATABASE CarRegistration;
GO

USE CarRegistration;
GO

IF SCHEMA_ID('raw') IS NULL       EXEC('CREATE SCHEMA raw');
IF SCHEMA_ID('clean') IS NULL     EXEC('CREATE SCHEMA clean');
IF SCHEMA_ID('analytics') IS NULL EXEC('CREATE SCHEMA analytics');
GO