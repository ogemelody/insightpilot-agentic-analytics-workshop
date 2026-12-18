{{ config(alias='property_monthly_metrics') }}
-- Exercise 2: complete the governed metric columns and document assumptions.
select * from {{ ref('raw_monthly_performance') }}
