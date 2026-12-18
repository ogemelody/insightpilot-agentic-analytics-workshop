DROP VIEW IF EXISTS portfolio_kpis;
CREATE VIEW portfolio_kpis AS
SELECT month, COUNT(DISTINCT property_id) AS active_properties, AVG(occupancy_rate) AS occupancy_rate,
       SUM(rent_target) AS rent_target, SUM(rent_collected) AS rent_collected,
       SUM(total_operating_cost) AS total_operating_cost, SUM(net_operating_income) AS net_operating_income,
       SUM(rent_collected) / NULLIF(SUM(rent_target), 0) AS rent_collection_rate
FROM property_monthly_metrics GROUP BY month;
