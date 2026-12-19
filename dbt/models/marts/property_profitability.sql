{{ config(alias='property_profitability') }}
select
    m.property_id,
    m.property_name,
    m.city,
    m.asset_type,
    count(*) as months_observed,
    round(avg(m.occupancy_rate), 4) as average_occupancy_rate,
    round(sum(m.rent_collected), 2) as total_rent_collected,
    round(sum(m.total_operating_cost), 2) as total_operating_cost,
    round(sum(m.net_operating_income), 2) as net_operating_income,
    round(sum(m.holding_cost), 2) as total_holding_cost,
    round(sum(m.net_operating_income) / p.acquisition_cost, 6) as observed_roi
from {{ ref('property_monthly_metrics') }} as m
join {{ ref('raw_properties') }} as p on p.property_id = m.property_id
group by m.property_id, m.property_name, m.city, m.asset_type, p.acquisition_cost
