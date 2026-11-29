USE EcommerceDW;
GO

CREATE TABLE warehouse.DimDate
(
    DateKey INT PRIMARY KEY,

    FullDate DATE,

    DayNumber INT,

    MonthNumber INT,

    MonthName NVARCHAR(20),

    QuarterNumber INT,

    YearNumber INT,

    WeekDayName NVARCHAR(20)
);