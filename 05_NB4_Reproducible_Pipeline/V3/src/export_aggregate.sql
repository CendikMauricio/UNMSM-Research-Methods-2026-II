-- Optional regeneration by an already authorized local analyst.
-- Read existing aggregated table only. No changes, credentials, or microdata.
-- Compare the returned eight rounded rows with data/cohort_summary.csv.
-- This statement is not executed by NB4.
BEGIN TRANSACTION READ ONLY;
SET LOCAL statement_timeout = '60s';
SET LOCAL lock_timeout = '4s';
WITH annual AS (
  SELECT anio AS year,
         sum(n) AS source_rows,
         coalesce(sum(n) FILTER (WHERE poblacion='OTRO_NIVEL_MODALIDAD'),0) AS other_level_rows,
         coalesce(sum(n) FILTER (WHERE poblacion='CLAVE_GRADO'),0) AS unresolved_rows,
         coalesce(sum(n) FILTER (WHERE poblacion='CANDIDATA'),0) AS candidate_rows,
         coalesce(sum(grado_previo_ok) FILTER (WHERE poblacion='CANDIDATA'),0) AS prior_grade_rows,
         coalesce(sum(estricta) FILTER (WHERE poblacion='CANDIDATA'),0) AS strict_history_rows,
         coalesce(sum(nuevos_bloque) FILTER (WHERE poblacion='CANDIDATA'),0) AS new_group_rows
  FROM analytics.dataset_ml_quality
  GROUP BY anio
)
SELECT year,
       (round(source_rows / 1000.0)*1000)::bigint AS source_rows,
       (round(other_level_rows / 1000.0)*1000)::bigint AS other_level_rows,
       (round(unresolved_rows / 1000.0)*1000)::bigint AS unresolved_rows,
       (round(candidate_rows / 1000.0)*1000)::bigint AS candidate_rows,
       (round(prior_grade_rows / 1000.0)*1000)::bigint AS prior_grade_rows,
       (round(strict_history_rows / 1000.0)*1000)::bigint AS strict_history_rows,
       CASE WHEN year <= 2020 THEN 'development'
            WHEN year IN (2021,2023) THEN 'embargo'
            WHEN year=2022 THEN 'validation'
            WHEN year=2024 THEN 'test'
            WHEN year=2025 THEN 'censored' END AS partition,
       (round(CASE WHEN year <= 2020 THEN candidate_rows
                   WHEN year IN (2022,2024) THEN new_group_rows
                   ELSE 0 END / 1000.0)*1000)::bigint AS reserved_rows
FROM annual
ORDER BY year;
ROLLBACK;
