# ============================================================
# VISUALIZACIÓN DE LA EPF
# ============================================================

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

from matplotlib.ticker import FuncFormatter, PercentFormatter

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
# 1. EVOLUCIÓN DEL GASTO MEDIO POR HOGAR
# ------------------------------------------------------------

def plot_epf_household_evolution(gasto_epf_total):

    """
    Representa la evolución del gasto medio anual por hogar
    en España durante el periodo 2016-2025.
    """

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(14, 6), dpi=110)

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Representamos la evolución del gasto medio
    sns.lineplot(
        data=gasto_epf_total,
        x='ano',
        y='gasto_hogar_anual',
        marker='o',
        markersize=7,
        linewidth=2.5,
        color='#245A81',
        errorbar=None,
        ax=ax
    )

    # Añadimos etiquetas con el valor de cada año
    for _, fila in gasto_epf_total.iterrows():

        # Bajamos la etiqueta de 2020 para evitar solapamientos
        if fila['ano'] == 2020:
            desplazamiento = (0, -10)
            alineacion_v = 'top'

        else:
            desplazamiento = (0, 9)
            alineacion_v = 'bottom'

        ax.annotate(
            f"{fila['gasto_hogar_anual']:,.0f} €".replace(',', '.'),
            (fila['ano'], fila['gasto_hogar_anual']),
            textcoords='offset points',
            xytext=desplazamiento,
            ha='center',
            va=alineacion_v,
            fontsize=9.5,
            bbox=dict(
                boxstyle='round,pad=0.2',
                facecolor='white',
                edgecolor='none',
                alpha=0.7
            )
        )

    # Título y subtítulo
    fig.suptitle(
        'Evolución del gasto medio anual por hogar (2016-2025)',
        fontsize=18,
        fontweight='bold',
        color='#1F2328',
        y=0.97
    )

    ax.set_title(
        'Gasto medio anual de los hogares españoles',
        fontsize=11,
        color='#59636E',
        pad=14
    )

    # Etiquetas de los ejes
    ax.set_xlabel(
        'Año',
        fontsize=13,
        labelpad=10
    )

    ax.set_ylabel(
        'Gasto medio por hogar (€ anuales)',
        fontsize=13,
        labelpad=10
    )

    # Ampliamos el eje Y para evitar que se corten las etiquetas
    max_gasto = gasto_epf_total['gasto_hogar_anual'].max()
    min_gasto = gasto_epf_total['gasto_hogar_anual'].min()

    ax.set_ylim(
        min_gasto - 1000,
        max_gasto + 1500
    )

    # Formato de los miles
    formato_miles = FuncFormatter(
        lambda x, pos: f"{x:,.0f}".replace(',', '.')
    )

    ax.yaxis.set_major_formatter(formato_miles)

    # Configuración del eje X
    ax.set_xticks(
        gasto_epf_total['ano'].astype(int)
    )

    ax.tick_params(
        axis='x',
        rotation=45
    )

    # Cuadrícula
    ax.grid(
        axis='y',
        linestyle='--',
        alpha=0.35
    )

    ax.set_axisbelow(True)

    # Eliminamos los bordes innecesarios
    sns.despine(ax=ax)

    # Fuente y autoría
    fig.text(
        0.01,
        0.015,
        'Fuente: INE · EPF · Elaboración propia',
        ha='left',
        va='bottom',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.99,
        0.015,
        f'Elaborado por: {AUTHOR_NAME}',
        ha='right',
        va='bottom',
        fontsize=9,
        color='#59636E'
    )

    # Ajustamos los márgenes
    fig.tight_layout(
        rect=[0, 0.05, 1, 0.93]
    )

        # Guardamos el gráfico antes de mostrarlo
    _guardar_figura(
        fig,
        'epf_evolucion_gasto_medio_hogar.png'
    )

    plt.show()


def plot_epf_person_evolution(gasto_epf_persona):

    fig, ax = plt.subplots(figsize=(16, 8))

    sns.lineplot(
        data=gasto_epf_persona,
        x='ano',
        y='gasto_anual_persona',
        marker='o',
        markersize=7,
        linewidth=2.5,
        color='#245A81',
        errorbar=None,
        ax=ax
    )

    # Añadimos etiquetas con el valor de cada año
    for _, fila in gasto_epf_persona.iterrows():

        if fila['ano'] == 2020:
            desplazamiento = (0, -10)
            alineacion_v = 'top'
        else:
            desplazamiento = (0, 9)
            alineacion_v = 'bottom'

        ax.annotate(
            f"{fila['gasto_anual_persona']:,.0f} €".replace(',', '.'),
            (fila['ano'], fila['gasto_anual_persona']),
            textcoords='offset points',
            xytext=desplazamiento,
            ha='center',
            va=alineacion_v,
            fontsize=9.5,
            bbox=dict(
                boxstyle='round,pad=0.2',
                facecolor='white',
                edgecolor='none',
                alpha=0.7
            )
        )

    # Títulos y etiquetas
    ax.set_title(
        'Evolución del gasto medio anual por persona (2016-2025)',
        fontsize=17,
        fontweight='bold',
        pad=20
    )
    ax.set_xlabel('Año', fontsize=13, labelpad=10)
    ax.set_ylabel('Gasto medio por persona (€ anuales)', fontsize=13, labelpad=10)

    # Ajustamos los límites del eje Y
    max_gasto = gasto_epf_persona['gasto_anual_persona'].max()
    min_gasto = gasto_epf_persona['gasto_anual_persona'].min()

    ax.set_ylim(min_gasto - 1000, max_gasto + 1500)

    # Formato de miles
    formato_miles = FuncFormatter(
        lambda x, pos: f"{x:,.0f}".replace(',', '.')
    )
    ax.yaxis.set_major_formatter(formato_miles)

    ax.set_xticks(gasto_epf_persona['ano'].astype(int))
    ax.tick_params(axis='x', rotation=45)

    ax.grid(axis='y', linestyle='--', alpha=0.35)
    ax.set_axisbelow(True)

    # Fuente y autoría
    fig.text(
        0.01, 0.015,
        'Fuente: INE · Encuesta de Presupuestos Familiares (EPF) · Elaboración propia',
        fontsize=9,
        color='#59636E'
    )
    fig.text(
        0.99, 0.015,
        AUTHOR_NAME,
        fontsize=9,
        color='#59636E',
        ha='right'
    )

    plt.tight_layout(rect=[0, 0.05, 1, 1])

    # Guardamos el gráfico antes de mostrarlo
    _guardar_figura(
        fig,
        'epf_evolucion_gasto_medio_persona.png'
    )

    plt.show()


def plot_epf_quintile_evolution(gasto_hogar_grupos, orden_grupos):

    # Definimos los quintiles y los años
    quintiles = sorted(gasto_hogar_grupos['quintil'].unique())
    anios = list(range(2016, 2026))

    # Escala común para todos los mapas
    vmin = gasto_hogar_grupos['gasto_medio'].min()
    vmax = gasto_hogar_grupos['gasto_medio'].max()

    ncols = 2
    nrows = (len(quintiles) + ncols - 1) // ncols

    fig, axes = plt.subplots(
        nrows=nrows,
        ncols=ncols,
        figsize=(18, 6 * nrows),
        squeeze=False
    )

    # Eje exclusivo para la barra de color
    cbar_ax = fig.add_axes([0.92, 0.15, 0.015, 0.7])

    # Creamos un mapa de calor por quintil
    for i, quintil in enumerate(quintiles):

        ax = axes.flat[i]

        datos_quintil = gasto_hogar_grupos.loc[
            gasto_hogar_grupos['quintil'] == quintil
        ]

        # Transformamos los datos en una matriz
        matriz = datos_quintil.pivot(
            index='grupos_nombre',
            columns='ano',
            values='gasto_medio'
        )

        matriz = matriz.reindex(
        index=orden_grupos,
        columns=anios
        )

        # Convertimos todos los valores de la matriz a formato float
        matriz = matriz.apply(
            pd.to_numeric,
            errors='coerce'
        ).astype('float64')

        # Representamos el mapa de calor
        sns.heatmap(
            data=matriz,
            cmap='YlOrRd',
            vmin=vmin,
            vmax=vmax,
            linewidths=0.3,
            linecolor='white',
            cbar=(i == 0),
            cbar_ax=cbar_ax if i == 0 else None,
            ax=ax
        )

        # Formato de la barra de color
        if i == 0:
            cbar_ax.set_ylabel(
                'Gasto medio anual por hogar (€)',
                fontsize=12,
                labelpad=12
            )

            formato_miles = FuncFormatter(
                lambda x, pos: f"{x:,.0f}".replace(',', '.')
            )
            cbar_ax.yaxis.set_major_formatter(formato_miles)

        ax.set_title(
            quintil.replace('_', ' ').title(),
            fontsize=14,
            fontweight='bold',
            pad=10
        )

        # Mostramos "Año" únicamente en el último mapa
        if i == len(quintiles) - 1:
            ax.set_xlabel('Año', fontsize=11)
        else:
            ax.set_xlabel('')

        # Ocultamos las etiquetas del eje Y en la columna derecha
        if i % 2 != 0:
            ax.set_ylabel('')
            ax.set_yticks([])
        else:
            ax.set_ylabel('Grupo de gasto', fontsize=11, labelpad=10)

        ax.tick_params(axis='x', rotation=0, labelsize=10)
        ax.tick_params(axis='y', rotation=0, labelsize=8)

    # Ocultamos los ejes sobrantes
    for i in range(len(quintiles), nrows * ncols):
        axes.flat[i].set_visible(False)

    # Título general
    fig.suptitle(
        'Evolución del gasto medio por hogar, grupo y quintil (2016-2025)',
        fontsize=18,
        fontweight='bold',
        y=0.98
    )

    # Ajustamos los márgenes
    fig.subplots_adjust(
        left=0.18,
        right=0.88,
        top=0.88,
        bottom=0.08,
        hspace=0.6,
        wspace=0.05
    )

        # Guardamos el conjunto de mapas de calor
    _guardar_figura(
        fig,
        'epf_evolucion_gasto_grupos_quintiles.png'
    )

    plt.show()


def plot_epf_quintile_budget_distribution(matriz_pct):

    # Preparamos las etiquetas del eje X
    etiquetas = [
        f"{quintil.replace('_', ' ').title()}\n{ano}"
        for quintil, ano in matriz_pct.index
    ]

    # Creamos el gráfico
    fig, ax = plt.subplots(figsize=(16, 8))

    # Preparamos las barras apiladas
    base = np.zeros(len(matriz_pct))

    colores = sns.color_palette(
        'Set3',
        n_colors=len(matriz_pct.columns)
    )

    # Representamos cada grupo de consumo
    for grupo, color in zip(matriz_pct.columns, colores):

        valores = matriz_pct[grupo].to_numpy(dtype=float)

        barras = ax.bar(
            etiquetas,
            valores,
            bottom=base,
            label=grupo,
            color=color,
            width=0.75,
            edgecolor='white',
            linewidth=1.2
        )

        # Añadimos etiquetas cuando el porcentaje supera el 4 %
        for rect, val in zip(barras, valores):

            if val >= 4.0:
                altura = rect.get_height()
                y_pos = rect.get_y() + altura / 2
                x_pos = rect.get_x() + rect.get_width() / 2

                ax.text(
                    x_pos,
                    y_pos,
                    f"{val:.0f}%",
                    ha='center',
                    va='center',
                    color='#333333',
                    fontsize=9,
                    fontweight='600'
                )

        # Actualizamos la base de las barras
        base += valores

    # Dibujamos líneas separadoras entre quintiles
    n_quintiles = len(matriz_pct.index.get_level_values('quintil').unique())

    for i in range(1, n_quintiles):
        ax.axvline(
            i * 2 - 0.5,
            color='gray',
            linestyle=':',
            linewidth=1.5,
            alpha=0.4
        )

    sns.despine()

    # Título y etiquetas
    ax.set_title(
        'Distribución del gasto por quintil: comparación 2016-2025',
        fontsize=18,
        fontweight='bold',
        pad=20
    )

    ax.set_xlabel('')
    ax.set_ylabel(
        'Distribución del gasto (%)',
        fontsize=12,
        labelpad=10
    )

    ax.set_ylim(0, 100)

    ax.yaxis.set_major_formatter(
        PercentFormatter(xmax=100, decimals=0)
    )

    ax.tick_params(axis='x', rotation=0, labelsize=11)
    ax.tick_params(axis='y', labelsize=10)

    ax.grid(axis='y', linestyle='--', alpha=0.3)
    ax.set_axisbelow(True)

    # Preparamos la leyenda
    handles, labels = ax.get_legend_handles_labels()

    fig.legend(
        handles[::-1],
        labels[::-1],
        title='Grupos de consumo\n(Ordenados por peso)',
        loc='center left',
        bbox_to_anchor=(0.73, 0.5),
        fontsize=10,
        title_fontsize=11,
        frameon=False,
        ncol=1
    )

    # Fuente y autoría
    fig.text(
        0.01, 0.015,
        'Fuente: INE · Encuesta de Presupuestos Familiares (EPF) · Elaboración propia',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.99, 0.015,
        AUTHOR_NAME,
        fontsize=9,
        color='#59636E',
        ha='right'
    )

    # Ajustamos los márgenes
    fig.subplots_adjust(
        left=0.06,
        right=0.70,
        top=0.90,
        bottom=0.15
    )

        # Guardamos el gráfico de distribución del presupuesto
    _guardar_figura(
        fig,
        'epf_distribucion_presupuesto_quintiles.png'
    )

    plt.show()


def plot_epf_quintile_horizontal_distribution(matriz_2016, matriz_2025):

    # Calculamos una escala común para los dos mapas
    vmax = max(
        matriz_2016.max().max(),
        matriz_2025.max().max()
    )

    # Creamos los dos mapas de calor
    fig, axes = plt.subplots(
        1, 2,
        figsize=(17, 9),
        sharey=True
    )

    # Mapa correspondiente a 2016
    sns.heatmap(
        matriz_2016,
        ax=axes[0],
        annot=True,
        fmt='.1f',
        cmap='YlOrRd',
        vmin=0,
        vmax=vmax,
        linewidths=0.5,
        cbar=False
    )

    # Mapa correspondiente a 2025
    sns.heatmap(
        matriz_2025,
        ax=axes[1],
        annot=True,
        fmt='.1f',
        cmap='YlOrRd',
        vmin=0,
        vmax=vmax,
        linewidths=0.5,
        cbar_kws={
            'label': 'Distribución horizontal del gasto (%)'
        }
    )

    # Títulos individuales
    axes[0].set_title(
        'Distribución horizontal del gasto (2016)',
        fontsize=14,
        fontweight='bold',
        pad=15
    )

    axes[1].set_title(
        'Distribución horizontal del gasto (2025)',
        fontsize=14,
        fontweight='bold',
        pad=15
    )

    # Etiquetas de los quintiles
    nombres_x = [
        quintil.replace('_', ' ').title()
        for quintil in matriz_2016.columns
    ]

    # Configuración de los ejes
    axes[0].set_ylabel(
        'Grupo de consumo',
        fontsize=12
    )

    axes[1].set_ylabel('')

    for ax in axes:
        ax.set_xlabel(
            'Quintil de gasto',
            fontsize=12,
            labelpad=10
        )

        ax.set_xticklabels(nombres_x)

        ax.tick_params(
            axis='x',
            rotation=0,
            labelsize=11
        )

        ax.tick_params(
            axis='y',
            rotation=0,
            labelsize=11
        )

    # Título general
    fig.suptitle(
        '¿Cómo se distribuye el gasto de cada categoría entre los quintiles?',
        fontsize=18,
        fontweight='bold',
        y=0.96
    )

    # Fuente y autoría
    fig.text(
        0.01, 0.015,
        'Fuente: INE · Encuesta de Presupuestos Familiares (EPF) · Elaboración propia',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.99, 0.015,
        AUTHOR_NAME,
        fontsize=9,
        color='#59636E',
        ha='right'
    )

    # Ajustamos los márgenes
    fig.subplots_adjust(
        left=0.22,
        top=0.85,
        bottom=0.13,
        wspace=0.03,
        right=0.92
    )

        # Guardamos la comparación de la distribución horizontal
    _guardar_figura(
        fig,
        'epf_distribucion_horizontal_quintiles_2016_2025.png'
    )

    plt.show()