DECLARE @StartDate DATE = '2016-01-01';
DECLARE @EndDate DATE = '2020-12-31';

WHILE @StartDate <= @EndDate
BEGIN

INSERT INTO warehouse.DimDate
VALUES
(
CONVERT(INT,FORMAT(@StartDate,'yyyyMMdd')),
@StartDate,
DAY(@StartDate),
MONTH(@StartDate),
DATENAME(MONTH,@StartDate),
DATEPART(QUARTER,@StartDate),
YEAR(@StartDate),
DATENAME(WEEKDAY,@StartDate)
)

SET @StartDate=DATEADD(DAY,1,@StartDate)

END



SELECT TOP 20 *
FROM warehouse.DimDate;

SELECT COUNT(*)
FROM warehouse.DimDate;


ALTER TABLE warehouse.FactSales

ADD DateKey INT;



UPDATE f

SET f.DateKey =
CONVERT(INT,
FORMAT(o.order_purchase_timestamp,'yyyyMMdd'))

FROM warehouse.FactSales f

JOIN transform.Orders o

ON f.order_id=o.order_id;




SELECT

d.YearNumber,

d.MonthName,

SUM(f.TotalAmount) Revenue

FROM warehouse.FactSales f

JOIN warehouse.DimDate d

ON f.DateKey=d.DateKey

GROUP BY

d.YearNumber,
d.MonthName

ORDER BY

d.YearNumber,
MIN(d.MonthNumber);


