{{ config(alias='portfolio_kpis') }}
-- Exercise 2: aggregate approved metrics by month.
select month, count(distinct property_id) as active_properties
from {{ ref('property_monthly_metrics') }} group by month
