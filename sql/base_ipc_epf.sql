-- Queremos estudiar cómo afecta la inflación a los hogares españoles según su quintil de gasto.

-- Se crea una consulta temporal para calcular la media de las tasas mensuales de variacion interanual del IPC
WITH ipc_anual AS (

    SELECT
        grupos_gasto,
        ano,
        AVG(total) AS inflacion_grupo

    FROM ipc

    WHERE tipo_dato = 'variacion_anual'
      AND grupos_gasto <> 'indice_general'

    GROUP BY grupos_gasto, ano
),

-- Consulta temporal para calcular el peso de cada grupo en el presupuesto de los quintiles
epf_pesos AS (

    SELECT
        quintil,
        grupos_gasto,
        ano,
        AVG(total) AS peso_gasto

    FROM epf

    WHERE tipo_gasto = 'distribucion_verticales'
      AND grupos_gasto NOT IN ('indice_general', 'total_gastos')

    GROUP BY quintil, grupos_gasto, ano
)

-- Unimos las bases
SELECT
    e.quintil,
    i.ano,
    i.grupos_gasto,

    ROUND(i.inflacion_grupo, 2) AS inflacion_grupo,
    ROUND(e.peso_gasto, 2) AS peso_gasto,

    ROUND(
        i.inflacion_grupo * e.peso_gasto / 100,
        4
    ) AS contribucion_inflacion

FROM ipc_anual AS i

INNER JOIN epf_pesos AS e
    ON i.grupos_gasto = e.grupos_gasto
    AND i.ano = e.ano

ORDER BY
    i.ano,
    e.quintil,
    i.grupos_gasto;