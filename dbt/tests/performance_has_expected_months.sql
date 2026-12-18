select property_id from {{ ref('property_monthly_metrics') }} group by property_id having count(distinct month) <> 6
