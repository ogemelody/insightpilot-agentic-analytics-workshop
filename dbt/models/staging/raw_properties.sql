{{ config(alias='raw_properties') }}
select cast(property_id as varchar) as property_id,
       cast(property_name as varchar) as property_name,
       cast(city as varchar) as city,
       cast(asset_type as varchar) as asset_type,
       cast(bedrooms as integer) as bedrooms,
       cast(acquisition_date as varchar) as acquisition_date,
       cast(acquisition_cost as double) as acquisition_cost,
       cast(monthly_rent_target as double) as monthly_rent_target,
       cast(monthly_holding_cost as double) as monthly_holding_cost
from {{ ref('properties') }}
