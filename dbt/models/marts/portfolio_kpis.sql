{{ config(alias='portfolio_kpis') }}
select
    month,
    count(distinct property_id) as active_properties,
    round(avg(occupancy_rate), 4) as occupancy_rate,
    round(sum(rent_target), 2) as rent_target,
    round(sum(rent_collected), 2) as rent_collected,
    round(sum(total_operating_cost), 2) as total_operating_cost,
    round(sum(net_operating_income), 2) as net_operating_income,
    round(sum(rent_collected) / nullif(sum(rent_target), 0), 4) as rent_collection_rate
from {{ ref('property_monthly_metrics') }} group by month
