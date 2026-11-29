import pandas as pd

dates = pd.date_range(
    start="2016-01-01",
    end="2020-12-31"
)

dim_date = pd.DataFrame({
    "FullDate": dates
})

dim_date["DateKey"] = dim_date["FullDate"].dt.strftime("%Y%m%d").astype(int)
dim_date["DayNumber"] = dim_date["FullDate"].dt.day
dim_date["MonthNumber"] = dim_date["FullDate"].dt.month
dim_date["MonthName"] = dim_date["FullDate"].dt.month_name()
dim_date["QuarterNumber"] = dim_date["FullDate"].dt.quarter
dim_date["YearNumber"] = dim_date["FullDate"].dt.year
dim_date["WeekDayName"] = dim_date["FullDate"].dt.day_name()

print(dim_date.head())