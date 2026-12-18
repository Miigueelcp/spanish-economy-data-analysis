import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from matplotlib.ticker import MultipleLocator, FormatStrFormatter

from src.config import AUTHOR_NAME, FIGURES_DIR

def _guardar_figura(fig, nombre_archivo):
    """
    Guarda una figura en el directorio de gráficos del proyecto.
    """

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig.savefig(
        FIGURES_DIR / nombre_archivo,
        dpi=110,
        bbox_inches='tight',
        facecolor='white'
    )

def plot_ipc_model_predictions(resultados_test, mejor_modelo_nombre):
    """
    Representa la comparación entre los valores reales y predichos
    del índice general del IPC en el conjunto de test.
    """

    fig, ax = plt.subplots(figsize=(14, 8), dpi=110)

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Valores reales
    ax.plot(
        resultados_test['fecha'],
        resultados_test['ipc_real'],
        marker='o',
        linewidth=2,
        label='IPC real',
        color='#245A81'
    )

    # Valores predichos
    ax.plot(
        resultados_test['fecha'],
        resultados_test['ipc_predicho'],
        marker='o',
        linestyle='--',
        linewidth=2,
        label='IPC predicho',
        color='#D95F02'
    )

    # Título y etiquetas
    ax.set_title(
        'Comparación entre IPC real y predicho',
        fontsize=17,
        fontweight='bold',
        pad=15
    )

    ax.set_xlabel('Fecha', fontsize=12, labelpad=10)
    ax.set_ylabel('Índice general del IPC', fontsize=12, labelpad=10)

    # Leyenda
    ax.legend(
        title=f'Modelo seleccionado: {mejor_modelo_nombre}',
        frameon=False
    )

    # Cuadrícula
    ax.grid(
        axis='y',
        linestyle='--',
        alpha=0.35
    )

    sns.despine()

    # Fuente y autoría
    fig.text(
        0.01,
        0.015,
        'Fuente: INE · IPC · Elaboración propia',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.99,
        0.015,
        AUTHOR_NAME,
        ha='right',
        fontsize=9,
        color='#59636E'
    )

    fig.tight_layout(rect=[0, 0.04, 1, 1])

    # Guardamos la comparación entre valores reales y predichos
    _guardar_figura(
        fig,
        'ml_ipc_comparacion_real_predicho.png'
    )

    plt.show()


def plot_ipc_2026_forecast(
    df_2026_inter,
    df_pred_inter,
    ipc_medio_2026,
    variacion_ipc_2026):
    """
    Representa la evolución observada y predicha del IPC general
    durante 2026.
    """

    # Definimos la última fecha observada
    ultima_fecha = df_2026_inter['fecha'].max()

    # Definimos la última fecha predicha
    ultima_fecha_predicha = df_pred_inter['fecha'].max()

    # Creamos el tramo que une la observación con las predicciones
    df_prevision = pd.concat([
        df_2026_inter.loc[
            df_2026_inter['fecha'] == ultima_fecha,
            ['fecha', 'total']
        ],
        df_pred_inter[['fecha', 'total']]
    ], ignore_index=True)

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(14, 7), dpi=110)

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Definimos los colores
    C_REAL = '#1f77b4'
    C_PRED = '#D95F02'
    C_TXT = '#1F2328'
    C_SUAVE = '#59636E'

    # --------------------------------------------------------
    # IPC OBSERVADO
    # --------------------------------------------------------

    ax.plot(
        df_2026_inter['fecha'],
        df_2026_inter['total'],
        color=C_REAL,
        linewidth=2.4,
        marker='o',
        markersize=5.5,
        label='IPC observado',
        zorder=3
    )

    # --------------------------------------------------------
    # IPC PREDICHO
    # --------------------------------------------------------

    ax.plot(
        df_prevision['fecha'],
        df_prevision['total'],
        color=C_PRED,
        linewidth=2.8,
        linestyle='--',
        marker='o',
        markersize=6.5,
        markerfacecolor='white',
        markeredgewidth=2,
        label='IPC predicho (oct-dic 2026)',
        zorder=4
    )

    # Media anual estimada
    ax.axhline(
        ipc_medio_2026,
        color=C_SUAVE,
        linewidth=1.3,
        linestyle=':',
        alpha=0.8,
        label='IPC medio anual estimado'
    )

    # Línea vertical y sombreado del tramo predicho
    ax.axvline(
        ultima_fecha,
        color=C_SUAVE,
        linestyle=':',
        linewidth=1.3,
        alpha=0.8
    )

    ax.axvspan(
        ultima_fecha,
        ultima_fecha_predicha,
        color=C_PRED,
        alpha=0.07
    )

    # --------------------------------------------------------
    # ETIQUETAS DE LOS VALORES OBSERVADOS
    # --------------------------------------------------------

    for idx, (_, fila) in enumerate(df_2026_inter.iterrows()):

        idx_txt = f"{fila['total']:.3f}".replace('.', ',')

        inter_txt = (
            f"{fila['var_interanual']:+.1f}%".replace('.', ',')
            if pd.notna(fila['var_interanual']) else ''
        )

        etiqueta = f"{idx_txt} ({inter_txt})" if inter_txt else idx_txt

        dy = 12 if idx % 2 == 0 else -18

        ax.annotate(
            etiqueta,
            (fila['fecha'], fila['total']),
            textcoords='offset points',
            xytext=(0, dy),
            ha='center',
            fontsize=7.8,
            fontweight='semibold',
            color=C_REAL,
            bbox=dict(
                boxstyle='round,pad=0.18',
                facecolor='white',
                edgecolor='none',
                alpha=0.88
            ),
            zorder=5
        )

    # --------------------------------------------------------
    # ETIQUETAS DE LOS VALORES PREDICHOS
    # --------------------------------------------------------

    for idx, (_, fila) in enumerate(df_pred_inter.iterrows()):

        idx_txt = f"{fila['total']:.3f}".replace('.', ',')

        inter_txt = (
            f"{fila['var_interanual']:+.1f}%".replace('.', ',')
            if pd.notna(fila['var_interanual']) else ''
        )

        etiqueta = f"{idx_txt} ({inter_txt})" if inter_txt else idx_txt

        dy = 13 if idx % 2 == 0 else -20

        ax.annotate(
            etiqueta,
            (fila['fecha'], fila['total']),
            textcoords='offset points',
            xytext=(0, dy),
            ha='center',
            fontsize=8.5,
            fontweight='semibold',
            color=C_PRED,
            bbox=dict(
                boxstyle='round,pad=0.2',
                facecolor='white',
                edgecolor='none',
                alpha=0.9
            ),
            zorder=5
        )

    # --------------------------------------------------------
    # TÍTULOS Y ETIQUETAS
    # --------------------------------------------------------

    fig.suptitle(
        'Evolución y predicción del IPC general en España · 2026',
        fontsize=20,
        fontweight='bold',
        color=C_TXT,
        x=0.06,
        ha='left',
        y=0.97
    )

    ax.set_title(
        'Índice general mensual y variación interanual (%) · '
        'Observado hasta septiembre y estimado octubre-diciembre',
        fontsize=11.5,
        color=C_SUAVE,
        loc='left',
        pad=14
    )

    ax.set_xlabel(
        'Meses de 2026',
        fontsize=11,
        color=C_TXT,
        labelpad=10
    )

    ax.set_ylabel(
        'Índice general del IPC',
        fontsize=11,
        color=C_TXT,
        labelpad=10
    )

    # Formato del eje temporal
    meses_2026 = pd.date_range(
        '2026-01-01',
        '2026-12-01',
        freq='MS'
    )

    etiquetas_es = [
        'Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun',
        'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'
    ]

    ax.set_xlim(
        pd.Timestamp('2025-12-15'),
        ultima_fecha_predicha + pd.DateOffset(days=20)
    )

    ax.set_xticks(meses_2026)
    ax.set_xticklabels(etiquetas_es)

    # Ajustamos el eje Y
    valores_2026 = pd.concat([
        df_2026_inter['total'],
        df_pred_inter['total']
    ])

    margen_superior = max(
        (valores_2026.max() - valores_2026.min()) * 0.22,
        0.35
    )

    ax.set_ylim(
        99.85,
        valores_2026.max() + margen_superior
    )

    ax.yaxis.set_major_locator(MultipleLocator(0.5))
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))

    # Cuadrícula
    ax.grid(
        axis='y',
        linestyle='-',
        color='#E5E8EB',
        linewidth=0.9
    )

    ax.set_axisbelow(True)

    # Leyenda
    ax.legend(
        frameon=False,
        fontsize=10,
        loc='upper left'
    )

    # Anotación del periodo de predicción
    ax.text(
        0.99,
        0.03,
        'Predicción: octubre-diciembre 2026',
        transform=ax.transAxes,
        ha='right',
        fontsize=9.5,
        color=C_PRED,
        fontweight='semibold'
    )

    # Media anual estimada y variación respecto a 2025
    var_anual_str = f'{variacion_ipc_2026:+.2f}%'.replace('.', ',')
    media_anual_str = f'{ipc_medio_2026:.3f}'.replace('.', ',')

    ax.text(
        0.01,
        0.03,
        f'IPC medio anual estimado: {media_anual_str} | '
        f'Variación frente a 2025: {var_anual_str}',
        transform=ax.transAxes,
        ha='left',
        fontsize=9.5,
        color=C_TXT,
        fontweight='semibold'
    )

    # Estilo
    ax.tick_params(
        axis='both',
        labelsize=9.5,
        length=0,
        colors=C_SUAVE
    )

    sns.despine(left=True)
    ax.spines['bottom'].set_color('#D0D7DE')

    # Fuente y autoría
    fig.text(
        0.01,
        0.015,
        'Fuente: INE · IPC · Elaboración propia',
        ha='left',
        va='bottom',
        fontsize=9,
        color=C_SUAVE
    )

    fig.text(
        0.99,
        0.015,
        AUTHOR_NAME,
        ha='right',
        va='bottom',
        fontsize=9,
        color=C_SUAVE
    )

    fig.tight_layout(rect=[0.02, 0.05, 1, 0.93])

    # Guardamos la evolución observada y predicha del IPC de 2026
    _guardar_figura(
        fig,
        'ml_ipc_prediccion_2026.png'
    )

    plt.show()


def plot_ipc_2027_forecast(
    df_2027_inter,
    ipc_medio_2027,
    variacion_ipc_2027):
    """
    Representa la predicción mensual del IPC general para 2027,
    incluyendo la variación interanual y la media anual estimada.
    """

    # Ordenamos las predicciones cronológicamente
    df_2027_inter = (
        df_2027_inter
        .sort_values('fecha')
        .reset_index(drop=True)
    )

    # Definimos los colores
    C_PRED = '#D95F02'
    C_TXT = '#1F2328'
    C_SUAVE = '#59636E'

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(14, 7), dpi=110)

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # --------------------------------------------------------
    # REPRESENTACIÓN DE LAS PREDICCIONES
    # --------------------------------------------------------

    ax.plot(
        df_2027_inter['fecha'],
        df_2027_inter['ipc'],
        color=C_PRED,
        linewidth=2.8,
        linestyle='--',
        marker='o',
        markersize=6.5,
        markerfacecolor='white',
        markeredgewidth=2,
        markeredgecolor=C_PRED,
        label='IPC predicho',
        zorder=4
    )

    # Representamos la media anual estimada
    ax.axhline(
        ipc_medio_2027,
        color=C_SUAVE,
        linewidth=1.3,
        linestyle=':',
        alpha=0.8,
        label='IPC medio anual estimado'
    )

    # --------------------------------------------------------
    # ETIQUETAS DE LOS DOCE MESES
    # --------------------------------------------------------

    for i, (_, fila) in enumerate(df_2027_inter.iterrows()):

        idx_txt = f"{fila['ipc']:.3f}".replace('.', ',')

        inter_txt = (
            f"({fila['var_interanual']:+.1f}%)".replace('.', ',')
            if pd.notna(fila['var_interanual']) else ''
        )

        texto_etiqueta = (
            f"{idx_txt}\n{inter_txt}"
            if inter_txt else idx_txt
        )

        # Alternamos las posiciones de las etiquetas
        dy = 13 if i % 2 == 0 else -26

        ax.annotate(
            texto_etiqueta,
            (fila['fecha'], fila['ipc']),
            textcoords='offset points',
            xytext=(0, dy),
            ha='center',
            fontsize=7.8,
            fontweight='semibold',
            color=C_PRED,
            bbox=dict(
                boxstyle='round,pad=0.2',
                facecolor='white',
                edgecolor='none',
                alpha=0.9
            ),
            zorder=5
        )

    # --------------------------------------------------------
    # TÍTULOS
    # --------------------------------------------------------

    fig.suptitle(
        'Predicción del IPC general en España · 2027',
        fontsize=20,
        fontweight='bold',
        color=C_TXT,
        x=0.06,
        ha='left',
        y=0.97
    )

    ax.set_title(
        'Evolución mensual estimada y variación interanual (%) · '
        'Enero-diciembre de 2027',
        fontsize=11.5,
        color=C_SUAVE,
        loc='left',
        pad=14
    )

    # --------------------------------------------------------
    # EJES
    # --------------------------------------------------------

    meses = [
        'Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun',
        'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'
    ]

    ax.set_xticks(df_2027_inter['fecha'])
    ax.set_xticklabels(meses)

    ax.set_xlabel(
        'Meses de 2027',
        fontsize=11,
        color=C_TXT,
        labelpad=10
    )

    ax.set_ylabel(
        'Índice general del IPC',
        fontsize=11,
        color=C_TXT,
        labelpad=10
    )

    # Límites del eje X
    ax.set_xlim(
        pd.Timestamp('2026-12-15'),
        pd.Timestamp('2028-01-15')
    )

    # Límites del eje Y
    valores_2027 = df_2027_inter['ipc']

    margen_y = max(
        (valores_2027.max() - valores_2027.min()) * 0.32,
        0.55
    )

    ax.set_ylim(
        valores_2027.min() - margen_y,
        valores_2027.max() + margen_y
    )

    # --------------------------------------------------------
    # CUADRÍCULA Y LEYENDA
    # --------------------------------------------------------

    ax.grid(
        axis='y',
        linestyle='-',
        color='#E5E8EB',
        linewidth=0.9
    )

    ax.set_axisbelow(True)

    ax.legend(
        frameon=False,
        fontsize=10,
        loc='upper left'
    )

    # Anotación con la media y su variación anual
    var_anual_str = (
        f"{variacion_ipc_2027:+.2f}%"
        .replace('.', ',')
    )

    media_anual_str = (
        f"{ipc_medio_2027:.3f}"
        .replace('.', ',')
    )

    ax.text(
        0.99,
        0.05,
        f'Media anual estimada: {media_anual_str} | '
        f'Variación media anual: {var_anual_str}',
        transform=ax.transAxes,
        ha='right',
        fontsize=10,
        color=C_PRED,
        fontweight='semibold'
    )

    # Estilo
    ax.tick_params(
        axis='both',
        labelsize=9.5,
        length=0,
        colors=C_SUAVE
    )

    sns.despine(left=True)
    ax.spines['bottom'].set_color('#D0D7DE')

    # --------------------------------------------------------
    # FUENTE Y AUTORÍA
    # --------------------------------------------------------

    fig.text(
        0.01,
        0.015,
        'Fuente: INE · IPC · Elaboración propia',
        ha='left',
        va='bottom',
        fontsize=9,
        color=C_SUAVE
    )

    fig.text(
        0.99,
        0.015,
        AUTHOR_NAME,
        ha='right',
        va='bottom',
        fontsize=9,
        color=C_SUAVE
    )

    fig.tight_layout(rect=[0.02, 0.05, 1, 0.93])

    # Guardamos la predicción mensual del IPC de 2027
    _guardar_figura(
        fig,
        'ml_ipc_prediccion_2027.png'
    )
    
    plt.show()