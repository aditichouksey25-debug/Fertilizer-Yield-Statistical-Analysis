select * from fertilizer_data;
select count(*) as total_farmers
from fertilizer_data;
select "Fertilizer", round(avg("Yield_q_ha"),2) as average_yield
from fertilizer_data
group by "Fertilizer";
select "Fertilizer", round(stddev("Yield_q_ha"),2) as standarddeviation_yield
from fertilizer_data
group by"Fertilizer";
select "Fertilizer", PERCENTILE_CONT(0.5) within group(order by "Yield_q_ha") as median
from fertilizer_data
group by "Fertilizer";
select "Fertilizer", round((stddev("Yield_q_ha")/sqrt(count(*))):: numeric,3) as standard_error
from fertilizer_data
group by"Fertilizer";
select "Fertilizer", round(avg("Yield_q_ha"),2) as mean,
round((avg("Yield_q_ha")-2.093*(stddev("Yield_q_ha")/sqrt(count(*))))::numeric,2) as lower_ci,
round((avg("Yield_q_ha")+2.093*(stddev("Yield_q_ha")/sqrt(count(*))))::numeric,2) as upper_ci
from fertilizer_data
group by "Fertilizer";
SELECT
CASE
WHEN
(
SELECT AVG("Yield_q_ha")
FROM fertilizer_data
WHERE "Fertilizer"='A'
)
>
(
SELECT AVG("Yield_q_ha")
FROM fertilizer_data
WHERE "Fertilizer"='Traditional'
)
THEN
'AI Insight: Fertilizer A shows higher average yield.'

ELSE
'AI Insight: No improvement detected.'
END;

