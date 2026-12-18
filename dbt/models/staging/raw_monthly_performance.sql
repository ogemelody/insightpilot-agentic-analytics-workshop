{{ config(alias='raw_monthly_performance') }}
select * from {{ ref('monthly_performance') }}
