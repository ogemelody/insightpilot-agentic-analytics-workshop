DROP VIEW IF EXISTS property_monthly_metrics;
CREATE VIEW property_monthly_metrics AS
SELECT f.performance_id, f.property_id, p.property_name, p.city, p.asset_type, f.month,
       f.occupancy_rate, f.rent_target, f.rent_collected, f.maintenance_cost,
       f.management_cost, f.taxes_insurance, p.monthly_holding_cost AS holding_cost,
       f.maintenance_cost + f.management_cost + f.taxes_insurance + p.monthly_holding_cost AS total_operating_cost,
       f.rent_collected - f.maintenance_cost - f.management_cost - f.taxes_insurance - p.monthly_holding_cost AS net_operating_income,
       f.rent_collected - f.rent_target AS rent_variance,
       CASE WHEN f.rent_target = 0 THEN 0 ELSE f.rent_collected / f.rent_target END AS rent_collection_rate
FROM raw_monthly_performance f JOIN raw_properties p USING (property_id);
