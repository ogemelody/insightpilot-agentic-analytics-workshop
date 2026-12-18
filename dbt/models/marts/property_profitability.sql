{{ config(alias='property_profitability') }}
-- Exercise 2: build a property-level profitability mart.
select property_id, count(*) as months_observed
from {{ ref('property_monthly_metrics') }} group by property_id
