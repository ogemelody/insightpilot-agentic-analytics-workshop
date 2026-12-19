{{ config(alias='raw_monthly_performance') }}
select
    cast(performance_id as varchar) as performance_id,
    cast(property_id as varchar) as property_id,
    cast(month as varchar) as month,
    cast(occupancy_rate as double) as occupancy_rate,
    cast(rent_target as double) as rent_target,
    cast(rent_collected as double) as rent_collected,
    cast(maintenance_cost as double) as maintenance_cost,
    cast(management_cost as double) as management_cost,
    cast(taxes_insurance as double) as taxes_insurance
from {{ ref('monthly_performance') }}
