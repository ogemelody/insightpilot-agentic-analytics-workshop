DROP VIEW IF EXISTS property_profitability;
CREATE VIEW property_profitability AS
SELECT property_id, property_name, city, asset_type, COUNT(*) AS months_observed,
       AVG(occupancy_rate) AS average_occupancy_rate, SUM(rent_collected) AS total_rent_collected,
       SUM(total_operating_cost) AS total_operating_cost, SUM(net_operating_income) AS net_operating_income,
       SUM(holding_cost) AS total_holding_cost
FROM property_monthly_metrics GROUP BY property_id, property_name, city, asset_type;
