{{ config(alias='property_monthly_metrics') }}
select
    f.performance_id,
    f.property_id,
    p.property_name,
    p.city,
    p.asset_type,
    f.month,
    f.occupancy_rate,
    f.rent_target,
    f.rent_collected,
    f.maintenance_cost,
    f.management_cost,
    f.taxes_insurance,
    p.monthly_holding_cost as holding_cost,
    f.maintenance_cost + f.management_cost + f.taxes_insurance + p.monthly_holding_cost as total_operating_cost,
    f.rent_collected - f.maintenance_cost - f.management_cost - f.taxes_insurance - p.monthly_holding_cost as net_operating_income,
    f.rent_collected - f.rent_target as rent_variance,
    case when f.rent_target = 0 then 0 else f.rent_collected / f.rent_target end as rent_collection_rate
from {{ ref('raw_monthly_performance') }} as f
join {{ ref('raw_properties') }} as p on p.property_id = f.property_id
