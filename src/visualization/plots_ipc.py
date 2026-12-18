# ============================================================
# VISUALIZACIÓN DEL IPC
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from src.visualization.labels import nombres_meses

from matplotlib.ticker import MaxNLocator, FuncFormatter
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

# ------------------------------------------------------------
# 1. EVOLUCIÓN HISTÓRICA DEL IPC (2002-2025)
# ------------------------------------------------------------

def plot_ipc_historical(ipc_anual):

    """
    Representa la evolución histórica del IPC nacional
    mediante la media anual del índice general.
    """

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(16, 8))

    # Representamos la evolución
    sns.lineplot(
        data=ipc_anual,
        x='ano',
        y='ipc_medio_anual',
        marker='o',
        markersize=7,
        linewidth=2.5,
        errorbar=None,
        ax=ax
    )

    # Formato del gráfico
    sns.despine()

    ax.set_title(
        'Evolución histórica del IPC (2002-2025)',
        fontsize=17,
        fontweight='bold',
        pad=20
    )

    ax.set_xlabel(
        'Año',
        fontsize=13,
        labelpad=10
    )

    ax.set_ylabel(
        'Índice general del IPC (media anual)',
        fontsize=13,
        labelpad=10
    )

    # Mostramos los años como números enteros
    ejes_anos = np.sort(ipc_anual['ano'].unique())

    ax.set_xticks(ejes_anos)
    ax.set_xticklabels(
        ejes_anos,
        rotation=45,
        fontsize=11,
        fontweight='500'
    )

    # Cuadrícula
    ax.grid(
        True,
        linestyle='--',
        alpha=0.4
    )

    plt.tight_layout()

    # Guardamos la evolución histórica del IPC
    _guardar_figura(
        fig,
        'ipc_evolucion_historica.png'
    )

    plt.show()


# ------------------------------------------------------------
# 2. EVOLUCIÓN MENSUAL DEL IPC EN 2026
# ------------------------------------------------------------

def plot_ipc_2026(df_evolucion_2026):

    """
    Representa la evolución mensual del índice general
    del IPC nacional durante 2026.
    """

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(16, 8))

    # Representamos la evolución mensual
    sns.lineplot(
        data=df_evolucion_2026,
        x='mes',
        y='total',
        marker='o',
        markersize=7,
        linewidth=2.5,
        errorbar=None,
        ax=ax
    )

    # Formato del gráfico
    sns.despine()

    ax.set_title(
        'Evolución del IPC en 2026',
        fontsize=17,
        fontweight='bold',
        pad=20
    )

    ax.set_xlabel(
        'Meses',
        fontsize=13,
        labelpad=10
    )

    ax.set_ylabel(
        'Índice del IPC',
        fontsize=13,
        labelpad=10
    )

    # Mostramos únicamente los meses disponibles
    meses = np.sort(
        df_evolucion_2026['mes']
        .dropna()
        .unique()
        .astype(int)
    )

    ax.set_xticks(meses)

    ax.set_xticklabels(
        [nombres_meses[mes] for mes in meses],
        rotation=45,
        ha='right',
        fontsize=11
    )

    # Cuadrícula
    ax.grid(
        True,
        linestyle='--',
        alpha=0.4
    )

    plt.tight_layout()

    # Guardamos la evolución mensual del IPC de 2026
    _guardar_figura(
        fig,
        'ipc_evolucion_mensual_2026.png'
    )

    plt.show()


# ============================================================
# 3. INCREMENTO ACUMULADO DEL IPC POR CCAA
# ============================================================

def plot_ipc_ccaa_incremento(ipc_incremento_pct):

    """
    Representa el incremento acumulado del IPC por CCAA
    mediante un mapa de calor.
    """

    fig, ax = plt.subplots(figsize=(16, 8))

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    sns.heatmap(
        data=ipc_incremento_pct,
        cmap='YlOrRd',
        linewidths=0.4,
        linecolor='white',
        cbar_kws={
            'label': 'Incremento acumulado del IPC respecto a 2002 (%)'
        },
        ax=ax
    )

    sns.despine()

    ax.set_title(
        'Evolución del incremento acumulado del IPC por CCAA (2002-2025)',
        fontsize=17,
        fontweight='bold',
        pad=20
    )

    ax.set_xlabel('Año', fontsize=13, labelpad=10)
    ax.set_ylabel('Comunidad Autónoma', fontsize=13, labelpad=10)

    ax.tick_params(axis='x', rotation=45, labelsize=10)
    ax.tick_params(axis='y', rotation=0, labelsize=10)

    plt.tight_layout()

    # Guardamos el incremento acumulado del IPC por CCAA
    _guardar_figura(
        fig,
        'ipc_incremento_acumulado_ccaa.png'
    )

    plt.show()


# ============================================================
# 4. EVOLUCIÓN DEL IPC POR GRUPOS DE CONSUMO
# ============================================================

def plot_ipc_group_evolution(df_medio_grupos, orden_grupos_2025):

    """
    Representa la evolución del IPC por grupos de consumo
    mediante gráficos individuales con FacetGrid.
    """

    # Definimos los límites comunes del eje Y
    valor_min = min(
        100,
        df_medio_grupos['indice_base_2002'].min()
    )

    valor_max = max(
        100,
        df_medio_grupos['indice_base_2002'].max()
    )

    rango = valor_max - valor_min
    margen = max(rango * 0.10, 5)

    limite_inferior = valor_min - margen
    limite_superior = valor_max + margen

    # Configuramos el estilo
    sns.set_theme(style='whitegrid', context='notebook')

    # Creamos los gráficos individuales
    grafico = sns.FacetGrid(
        data=df_medio_grupos,
        col='grupos_nombre',
        col_wrap=3,
        height=2.7,
        aspect=1.5,
        sharex=True,
        sharey=True,
        col_order=orden_grupos_2025
    )

    # Representamos la evolución de cada grupo
    grafico.map_dataframe(
        sns.lineplot,
        x='ano',
        y='indice_base_2002',
        linewidth=2.5,
        color='#245A81',
        marker='o',
        markersize=4,
        errorbar=None
    )

    # Personalizamos cada gráfico
    for ax, grupo in zip(grafico.axes.flat, orden_grupos_2025):

        # Línea de referencia en 100
        ax.axhline(
            100,
            color='#59636E',
            linestyle='--',
            linewidth=1.1,
            alpha=0.8,
            zorder=2
        )

        # Recuperamos el valor final de 2025
        valor_final = df_medio_grupos.loc[
            (df_medio_grupos['grupos_nombre'] == grupo) &
            (df_medio_grupos['ano'] == 2025),
            'indice_base_2002'
        ].iloc[0]

        # Destacamos el último valor
        ax.scatter(
            2025,
            valor_final,
            color='#C45145',
            edgecolor='white',
            linewidth=1,
            s=65,
            zorder=5
        )

        # Calculamos el incremento acumulado
        subida = valor_final - 100

        etiqueta = f'{subida:+.1f}%'.replace('.', ',')

        ax.annotate(
            etiqueta,
            xy=(2025, valor_final),
            xytext=(7, 0),
            textcoords='offset points',
            ha='left',
            va='center',
            fontsize=9,
            fontweight='bold',
            color='#A83F35',
            zorder=6
        )

        # Límites comunes
        ax.set_ylim(limite_inferior, limite_superior)
        ax.set_xlim(2001.5, 2028)

        # Años del eje X
        ax.set_xticks([2002, 2008, 2014, 2020, 2025])
        ax.tick_params(axis='x', rotation=0, labelsize=9)
        ax.tick_params(axis='y', labelsize=8)

        # Cuadrícula
        ax.yaxis.set_major_locator(MaxNLocator(nbins=4))
        ax.grid(axis='y', linestyle='--', alpha=0.3)
        ax.grid(axis='x', visible=False)

        sns.despine(ax=ax)

    # Títulos y etiquetas generales
    grafico.set_titles(
        col_template='{col_name}',
        size=10,
        fontweight='bold'
    )

    grafico.set_axis_labels('', '')

    grafico.figure.supylabel(
        'IPC (Base 2002 = 100)',
        fontsize=11,
        x=0.025
    )

    grafico.figure.supxlabel(
        'Año',
        fontsize=11,
        y=0.06
    )

    grafico.figure.suptitle(
        '¿Qué grupos de consumo han experimentado mayores subidas de precio?',
        fontsize=18,
        fontweight='bold',
        y=0.97
    )

    grafico.figure.text(
        0.5,
        0.91,
        'Evolución del IPC por grupos de consumo en España · 2002-2025',
        ha='center',
        fontsize=11,
        color='#59636E'
    )

    # Fuente y autoría
    grafico.figure.text(
        0.09,
        0.02,
        'Fuente: INE · Elaboración propia',
        ha='left',
        fontsize=9,
        color='#59636E'
    )

    grafico.figure.text(
        0.97,
        0.02,
        f'Elaborado por: {AUTHOR_NAME}',
        ha='right',
        fontsize=9,
        color='#59636E'
    )

    # Ajustamos los espacios
    grafico.figure.subplots_adjust(
        left=0.09,
        right=0.97,
        top=0.86,
        bottom=0.12,
        hspace=0.48,
        wspace=0.25
    )

    # Guardamos la evolución del IPC por grupos de consumo
    _guardar_figura(
        grafico.figure,
        'ipc_evolucion_grupos_consumo.png'
    )

    plt.show()

# ============================================================
# 5. EVOLUCIÓN DE LA INFLACIÓN INTERANUAL
# ============================================================

def plot_ipc_interannual(ipc_anual_interanual):

    """
    Representa la evolución de la inflación interanual
    en España entre 2002 y 2025.

    Se destacan los años con la mayor y menor tasa media
    anual del periodo.
    """

    # Identificamos los años con el máximo y el mínimo
    fila_max = ipc_anual_interanual.loc[
        ipc_anual_interanual['tasa_media_anual'].idxmax()
    ]

    fila_min = ipc_anual_interanual.loc[
        ipc_anual_interanual['tasa_media_anual'].idxmin()
    ]

    # Preparamos los datos para la visualización
    anios = ipc_anual_interanual['ano'].astype(int).to_numpy()
    tasas = ipc_anual_interanual['tasa_media_anual'].to_numpy()

    # Configuramos el estilo general
    sns.set_theme(style='whitegrid', context='notebook')

    fig, ax = plt.subplots(figsize=(15, 8))

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Sombreado de las tasas positivas
    ax.fill_between(
        anios,
        tasas,
        0,
        where=(tasas >= 0),
        interpolate=True,
        color='#DCEAF4',
        alpha=0.75,
        zorder=1
    )

    # Sombreado de las tasas negativas
    ax.fill_between(
        anios,
        tasas,
        0,
        where=(tasas < 0),
        interpolate=True,
        color='#F7E4D8',
        alpha=0.8,
        zorder=1
    )

    # Dibujamos la línea principal
    ax.plot(
        anios,
        tasas,
        color='#245A81',
        marker='o',
        linewidth=2.8,
        markersize=5.5,
        markerfacecolor='white',
        markeredgecolor='#245A81',
        markeredgewidth=1.7,
        zorder=3
    )

    # Identificamos los años del máximo y mínimo
    anio_max = int(fila_max['ano'])
    anio_min = int(fila_min['ano'])

    # Añadimos las etiquetas de inflación de cada año
    for i, (anio, tasa) in enumerate(zip(anios, tasas)):

        # Evitamos duplicar las etiquetas del máximo y mínimo
        if anio in (anio_max, anio_min):
            continue

        # Determinamos la posición de las etiquetas
        if i == 0 or tasas[i] > tasas[i - 1]:
            desplazamiento = 10
            alineacion_v = 'bottom'

        else:
            desplazamiento = -15
            alineacion_v = 'top'

        ax.annotate(
            f'{tasa:.1f}%',
            xy=(anio, tasa),
            xytext=(0, desplazamiento),
            textcoords='offset points',
            ha='center',
            va=alineacion_v,
            fontsize=8.5,
            color='#334155',
            zorder=4,
            bbox=dict(
                boxstyle='round,pad=0.15',
                facecolor='white',
                edgecolor='none',
                alpha=0.7
            )
        )

    # Línea de referencia de inflación cero
    ax.axhline(
        0,
        color='#59636E',
        linestyle='--',
        linewidth=1.3,
        alpha=0.8,
        zorder=2
    )

    # Destacamos el máximo
    ax.scatter(
        fila_max['ano'],
        fila_max['tasa_media_anual'],
        color='#C45145',
        linewidth=1.2,
        s=110,
        zorder=5
    )

    ax.annotate(
        f"Máximo\n{fila_max['tasa_media_anual']:.1f}% ({anio_max})",
        xy=(fila_max['ano'], fila_max['tasa_media_anual']),
        xytext=(0, 22),
        textcoords='offset points',
        ha='center',
        va='bottom',
        fontsize=10,
        fontweight='bold',
        color='#A83F35',
        bbox=dict(
            boxstyle='round,pad=0.45',
            facecolor='white',
            edgecolor='#C45145',
            alpha=0.97
        ),
        arrowprops=dict(
            arrowstyle='-',
            color='#C45145',
            linewidth=1.2
        ),
        zorder=6
    )

    # Destacamos el mínimo
    ax.scatter(
        fila_min['ano'],
        fila_min['tasa_media_anual'],
        color='#D28B36',
        edgecolor='white',
        linewidth=1.2,
        s=110,
        zorder=5
    )

    ax.annotate(
        f"Mínimo\n{fila_min['tasa_media_anual']:.1f}% ({anio_min})",
        xy=(fila_min['ano'], fila_min['tasa_media_anual']),
        xytext=(0, -25),
        textcoords='offset points',
        ha='center',
        va='top',
        fontsize=10,
        fontweight='bold',
        color='#99601C',
        bbox=dict(
            boxstyle='round,pad=0.45',
            facecolor='white',
            edgecolor='#D28B36',
            alpha=0.97
        ),
        arrowprops=dict(
            arrowstyle='-',
            color='#D28B36',
            linewidth=1.2
        ),
        zorder=6
    )

    # Títulos y subtítulos
    fig.suptitle(
        'Evolución de la inflación interanual en España',
        fontsize=20,
        fontweight='bold',
        x=0.5,
        y=0.96
    )

    ax.set_title(
        'Media anual de las tasas mensuales de variación interanual del IPC general · 2002-2025',
        fontsize=11,
        color='#59636E',
        pad=18
    )

    # Etiquetas de los ejes
    ax.set_xlabel('Año', fontsize=12, labelpad=12)

    ax.set_ylabel(
        'Tasa de variación interanual (%)',
        fontsize=12,
        labelpad=12
    )

    # Mostramos años alternos
    anios_ticks = [
        a for a in anios
        if a % 2 == 0 or a in (2002, 2025)
    ]

    ax.set_xticks(anios_ticks)

    ax.tick_params(
        axis='x',
        labelrotation=0,
        labelsize=10
    )

    ax.tick_params(
        axis='y',
        labelsize=10
    )

    # Formato del eje Y
    ax.yaxis.set_major_locator(MaxNLocator(nbins=7))

    ax.yaxis.set_major_formatter(
        FuncFormatter(lambda valor, _: f'{valor:.1f}%')
    )

    # Márgenes para evitar que las anotaciones queden cortadas
    rango = tasas.max() - tasas.min()
    margen = max(rango * 0.22, 0.8)

    ax.set_ylim(
        min(tasas.min(), 0) - margen,
        max(tasas.max(), 0) + margen
    )

    ax.set_xlim(
        anios.min() - 0.5,
        anios.max() + 0.5
    )

    # Cuadrícula
    ax.grid(
        axis='y',
        linestyle='--',
        linewidth=0.7,
        alpha=0.35
    )

    ax.grid(axis='x', visible=False)

    sns.despine(ax=ax)

    # Fuente y autoría
    fig.text(
        0.07,
        0.035,
        'Fuente: INE · Elaboración propia',
        ha='left',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.93,
        0.035,
        f'Elaborado por: {AUTHOR_NAME}',
        ha='right',
        fontsize=9,
        color='#59636E',
        fontweight='medium'
    )

    # Ajustamos los márgenes
    fig.subplots_adjust(
        left=0.09,
        right=0.97,
        top=0.84,
        bottom=0.16
    )

    # Guardamos la evolución de la inflación interanual
    _guardar_figura(
        fig,
        'ipc_evolucion_inflacion_interanual.png'
    )

    plt.show()

# ============================================================
# 6. PATRONES ESTACIONALES DE LA INFLACIÓN
# ============================================================

def plot_ipc_monthly_pattern(matriz_mensual):

    """
    Representa mediante un mapa de calor los patrones
    estacionales de la variación mensual del IPC por
    grupo de consumo durante 2002-2025.
    """

    # Nombres abreviados de los meses
    nombres_meses = [
        'Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun',
        'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic'
    ]

    # Configuramos el estilo general
    sns.set_theme(style='white', context='notebook')

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(18, 10))

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Limitamos la escala cromática a ±2,5 %
    limite = 2.5

    # Representamos el mapa de calor
    sns.heatmap(
        data=matriz_mensual,
        cmap='RdYlBu_r',
        vmin=-limite,
        vmax=limite,
        center=0,
        annot=True,
        fmt='.2f',
        annot_kws={
            'size': 10,
            'weight': 'medium'
        },
        linewidths=0.6,
        linecolor='white',
        cbar_kws={
            'label': 'Variación mensual media (%)',
            'shrink': 0.85,
            'pad': 0.02,
            'extend': 'both'
        },
        ax=ax
    )

    # Título y subtítulo
    fig.suptitle(
        '¿En qué meses se producen las mayores subidas de precios?',
        fontsize=19,
        fontweight='bold',
        y=0.97
    )

    ax.set_title(
        'Patrón estacional de la variación mensual del IPC por grupo de consumo · España (2002-2025)',
        fontsize=10.5,
        color='#59636E',
        pad=16
    )

    # Etiquetas de los ejes
    ax.set_xlabel(
        'Mes del año',
        fontsize=12,
        labelpad=12
    )

    ax.set_ylabel(
        'Grupo de consumo',
        fontsize=12,
        labelpad=12
    )

    # Personalizamos las etiquetas
    ax.tick_params(
        axis='x',
        rotation=0,
        labelsize=10
    )

    ax.tick_params(
        axis='y',
        rotation=0,
        labelsize=10
    )

    # Mejoramos la barra de color
    colorbar = ax.collections[0].colorbar

    colorbar.ax.tick_params(labelsize=9)

    colorbar.set_label(
        'Variación mensual media (%)',
        fontsize=10,
        labelpad=10
    )

    # Eliminamos elementos visuales innecesarios
    sns.despine(
        ax=ax,
        left=True,
        bottom=True
    )

    # Fuente y autoría
    fig.text(
        0.06,
        0.018,
        'Fuente: INE · Elaboración propia',
        ha='left',
        fontsize=9.5,
        color='#59636E'
    )

    fig.text(
        0.94,
        0.018,
        f'Elaborado por: {AUTHOR_NAME}',
        ha='right',
        fontsize=9.5,
        color='#59636E'
    )

    fig.text(
        0.5,
        0.038,
        'Nota: escala cromática limitada a ±2,5 %. Las etiquetas muestran los valores reales.',
        ha='center',
        fontsize=9.5,
        color='#59636E'
    )

    # Ajustamos los márgenes
    fig.subplots_adjust(
        left=0.20,
        right=0.95,
        top=0.87,
        bottom=0.16
    )

    # Guardamos los patrones estacionales de la inflación
    _guardar_figura(
        fig,
        'ipc_patrones_estacionales_inflacion.png'
    )
    
    plt.show()