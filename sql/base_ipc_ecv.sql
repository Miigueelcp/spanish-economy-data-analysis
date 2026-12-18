-- Estudiaremos la relación de la evolución entre la inflacion por CCAA con la renta neta media de esas mismas ccaa

WITH ipc_anual AS(

    SELECT
        ccaa,
        grupos_gasto,
        ano,
        AVG(total) AS inflacion_anual

    FROM ipc

    WHERE tipo_dato = 'variacion_anual'
        AND grupos_gasto <> 'indice_general'

    GROUP BY
        ccaa,
        grupos_gasto,
        ano
),

-- Convertimos los cuatro indicadores de renta en columnas
ecv_rentas AS (

    SELECT
        ccaa,
        ano,

        AVG(
            CASE WHEN tipo_renta = 'renta_neta_persona'
            THEN total END
        ) AS renta_persona,

        AVG(
            CASE WHEN tipo_renta = 'renta_unidad_consumo'
            THEN total END
        ) AS renta_unidad_consumo,

        AVG(
            CASE WHEN tipo_renta = 'renta_persona_alquiler_imputado'
            THEN total END
        ) AS renta_persona_alquiler,

        AVG(
            CASE WHEN tipo_renta = 'renta_unidad_consumo_alquiler_imputado'
            THEN total END
        ) AS renta_unidad_consumo_alquiler

    FROM ecv

    WHERE tipo_renta IN (
        'renta_neta_persona',
        'renta_unidad_consumo',
        'renta_persona_alquiler_imputado',
        'renta_unidad_consumo_alquiler_imputado'
    )

    GROUP BY
        ccaa,
        ano
)


-- COnstruimos la tabla final
SELECT
    i.ccaa,
    i.ano,
    i.grupos_gasto,

    ROUND(i.inflacion_anual, 2) AS inflacion_anual,
    ROUND(e.renta_persona, 2) AS renta_persona,
    ROUND(e.renta_unidad_consumo, 2) AS renta_unidad_consumo,
    ROUND(e.renta_persona_alquiler, 2) AS renta_persona_alquiler,
    ROUND(e.renta_unidad_consumo_alquiler, 2) AS renta_unidad_consumo_alquiler

FROM ipc_anual as i

INNER JOIN ecv_rentas as e
    ON i.ccaa = e.ccaa
    AND i.ano = e.ano

ORDER BY
    i.ccaa,
    i.ano,
    i.grupos_gasto;



