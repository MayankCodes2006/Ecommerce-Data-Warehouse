USE EcommerceDW;
GO

CREATE TABLE warehouse.ETL_Metadata
(
    PipelineName NVARCHAR(100) PRIMARY KEY,
    LastLoadDate DATETIME
);


INSERT INTO warehouse.ETL_Metadata
VALUES
(
'CustomerPipeline',
'1900-01-01'
);