select * from {{ ref('property_monthly_metrics') }} where occupancy_rate < 0 or occupancy_rate > 1
