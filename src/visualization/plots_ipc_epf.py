import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from matplotlib.lines import Line2D
from matplotlib.ticker import FormatStrFormatter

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

def plot_ipc_epf_correlation(matriz_corr_ipc_epf):

    # Asignamos nombres legibles a las variables
    nombres_limpios = {
        'ano': 'Año',
        'inflacion_grupo': 'Tasa de inflación (%)',
        'peso_gasto': 'Peso en el gasto (%)',
        'contribucion_inflacion': 'Contribución a la inflación (p.p.)'
    }

    matriz_corr = matriz_corr_ipc_epf.rename(
        index=nombres_limpios,
        columns=nombres_limpios
    )

    # Creamos una máscara para ocultar el triángulo superior
    mask = np.triu(
        np.ones_like(matriz_corr, dtype=bool)
    )

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(12, 9))

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Representamos la matriz de correlaciones
    sns.heatmap(
        matriz_corr,
        mask=mask,
        annot=True,
        cmap='RdBu_r',
        center=0,
        fmt='.2f',
        vmin=-1,
        vmax=1,
        square=True,
        linewidths=1.5,
        linecolor='white',
        annot_kws={
            'size': 12,
            'fontweight': 'bold'
        },
        cbar_kws={
            'shrink': 0.78,
            'label': 'Correlación de Pearson',
            'pad': 0.04
        },
        ax=ax
    )

    # Título y subtítulo
    fig.suptitle(
        'Matriz de correlaciones lineales',
        fontsize=20,
        fontweight='bold',
        y=0.96
    )

    ax.set_title(
        'Relación entre el tiempo, la inflación y la estructura del gasto · 2016-2025',
        fontsize=11,
        color='#59636E',
        pad=22
    )

    # Etiquetas de los ejes
    ax.set_xticklabels(
        ax.get_xticklabels(),
        rotation=35,
        ha='right',
        fontsize=9.5
    )

    ax.tick_params(
        axis='y',
        rotation=0,
        labelsize=9.5
    )

    # Formato de la barra de color
    cbar = ax.collections[0].colorbar
    cbar.ax.tick_params(labelsize=9)
    cbar.set_label(
        'Correlación de Pearson',
        fontsize=10,
        color='#444444'
    )

    # Fuente y autoría
    fig.text(
        0.06,
        0.035,
        'Fuente: INE · IPC y EPF · Elaboración propia',
        ha='left',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.94,
        0.035,
        AUTHOR_NAME,
        ha='right',
        fontsize=9,
        color='#59636E'
    )

    # Ajustamos los márgenes
    fig.subplots_adjust(
        left=0.18,
        right=0.92,
        top=0.84,
        bottom=0.19
    )

    # Guardamos la matriz de correlaciones
    _guardar_figura(
        fig,
        'ipc_epf_matriz_correlaciones.png'
    )

    plt.show()


def plot_ipc_epf_metric_distributions(df_metricas):

    # Definimos los nombres legibles de las variables
    nombres_limpios = {
        'inflacion_grupo': 'Tasa de inflación (%)',
        'peso_gasto': 'Peso en el gasto (%)',
        'contribucion_inflacion': 'Contribución a la inflación (p.p.)'
    }

    variables_metricas = list(nombres_limpios.keys())

    # ========================================================
    # 1. HISTOGRAMAS Y CURVAS DE DENSIDAD
    # ========================================================

    fig1, axes1 = plt.subplots(
        nrows=1,
        ncols=3,
        figsize=(18, 6)
    )

    for i, col in enumerate(variables_metricas):

        sns.histplot(
            data=df_metricas,
            x=col,
            kde=True,
            stat='density',
            color='#1e56a0',
            edgecolor='white',
            alpha=0.7,
            ax=axes1[i]
        )

        axes1[i].set_title(
            nombres_limpios[col],
            fontsize=13,
            fontweight='bold',
            pad=12
        )

        axes1[i].set_xlabel('')
        axes1[i].set_ylabel(
            'Densidad' if i == 0 else ''
        )

    # Eliminamos los bordes superior y derecho
    sns.despine(fig=fig1)

    fig1.suptitle(
        'Análisis de distribución y normalidad (Histogramas y curvas KDE)',
        fontsize=17,
        fontweight='bold'
    )

    # Fuente y autoría
    fig1.text(
        0.01,
        0.015,
        'Fuente: INE · IPC y EPF · Elaboración propia',
        fontsize=9,
        color='#59636E'
    )

    fig1.text(
        0.99,
        0.015,
        AUTHOR_NAME,
        ha='right',
        fontsize=9,
        color='#59636E'
    )

    fig1.tight_layout(rect=[0, 0.04, 1, 0.94])

    # Guardamos los histogramas y las curvas de densidad
    _guardar_figura(
        fig1,
        'ipc_epf_distribucion_histogramas_kde.png'
    )

    plt.show()

    # ========================================================
    # 2. DIAGRAMAS DE CAJAS
    # ========================================================

    fig2, axes2 = plt.subplots(
        nrows=1,
        ncols=3,
        figsize=(18, 6)
    )

    for i, col in enumerate(variables_metricas):

        sns.boxplot(
            data=df_metricas,
            x=col,
            color='#4cb140',
            width=0.4,
            linewidth=1.5,
            fliersize=6,
            ax=axes2[i]
        )

        axes2[i].set_title(
            nombres_limpios[col],
            fontsize=13,
            fontweight='bold',
            pad=12
        )

        axes2[i].set_xlabel('')

        # Cuadrícula para facilitar la lectura
        axes2[i].grid(
            axis='x',
            linestyle='--',
            alpha=0.4
        )

    sns.despine(fig=fig2)

    fig2.suptitle(
        'Detección de valores atípicos (Diagramas de caja)',
        fontsize=17,
        fontweight='bold'
    )

    # Fuente y autoría
    fig2.text(
        0.01,
        0.015,
        'Fuente: INE · IPC y EPF · Elaboración propia',
        fontsize=9,
        color='#59636E'
    )

    fig2.text(
        0.99,
        0.015,
        AUTHOR_NAME,
        ha='right',
        fontsize=9,
        color='#59636E'
    )

    fig2.tight_layout(rect=[0, 0.04, 1, 0.94])

    # Guardamos los diagramas de cajas
    _guardar_figura(
        fig2,
        'ipc_epf_distribucion_boxplots.png'
    )

    plt.show()


def plot_ipc_epf_group_contribution(grupo_inflacion):

    # Configuramos el estilo general
    sns.set_theme(style='white', context='notebook')

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(16, 8))

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Fijamos los límites de la escala cromática
    limite = 0.60

    # Representamos el mapa de calor
    sns.heatmap(
        data=grupo_inflacion,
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
            'label': 'Contribución a la inflación (p.p.)',
            'shrink': 0.85,
            'pad': 0.02,
            'extend': 'both'
        },
        ax=ax
    )

    sns.despine(left=True, bottom=True)

    # Título y subtítulo
    fig.suptitle(
        'Contribución de los grupos de consumo a la inflación',
        fontsize=18,
        fontweight='bold',
        y=0.98
    )

    ax.set_title(
        'Contribución media por quintil de gasto · 2016-2025',
        fontsize=11,
        color='#59636E',
        pad=15
    )

    # Etiquetas de los ejes
    ax.set_xlabel(
        'Año',
        fontsize=12,
        fontweight='bold',
        labelpad=10
    )

    ax.set_ylabel(
        'Grupos de consumo',
        fontsize=12,
        fontweight='bold',
        labelpad=10
    )

    ax.tick_params(axis='x', rotation=45, labelsize=9)
    ax.tick_params(axis='y', rotation=0, labelsize=9)

    # Fuente y autoría
    fig.text(
        0.06,
        0.015,
        'Fuente: INE · IPC y EPF · Elaboración propia',
        ha='left',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.94,
        0.015,
        AUTHOR_NAME,
        ha='right',
        fontsize=9,
        color='#59636E'
    )

    # Nota metodológica
    fig.text(
        0.5,
        0.038,
        'Nota: escala cromática limitada a ±0,6 p.p.; las etiquetas muestran los valores reales. '
        'Se representa el promedio de las contribuciones de los quintiles.',
        ha='center',
        fontsize=9,
        color='#59636E'
    )

    # Ajustamos los márgenes
    fig.subplots_adjust(
        left=0.22,
        right=0.94,
        top=0.87,
        bottom=0.17
    )

    # Guardamos la contribución de los grupos de consumo
    _guardar_figura(
        fig,
        'ipc_epf_contribucion_grupos_consumo.png'
    )

    plt.show()


def plot_ipc_epf_contribution_ranking(ranking_grupos):

    # Definimos el orden de los grupos, de mayor a menor contribución
    orden_grupos = ranking_grupos['grupos_nombre'].tolist()

    # Creamos el gráfico
    fig, ax = plt.subplots(figsize=(16, 8))

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    sns.barplot(
        data=ranking_grupos,
        x='contribucion_media',
        y='grupos_nombre',
        order=orden_grupos,
        hue='grupos_nombre',
        palette='viridis',
        legend=False,
        errorbar=None,
        ax=ax
    )

    # Título y subtítulo
    fig.suptitle(
        'Ranking de los grupos de consumo según su contribución a la inflación',
        fontsize=18,
        fontweight='bold',
        y=0.98
    )

    ax.set_title(
        'Contribución media por grupo durante el periodo 2016-2025',
        fontsize=11,
        color='#59636E',
        pad=15
    )

    # Etiquetas de los ejes
    ax.set_xlabel(
        'Contribución media a la inflación (p.p.)',
        fontsize=12,
        fontweight='bold',
        labelpad=10
    )

    ax.set_ylabel(
        'Grupos de consumo',
        fontsize=12,
        fontweight='bold',
        labelpad=10
    )

    # Formato de los ejes
    ax.tick_params(axis='x', rotation=0, labelsize=10)
    ax.tick_params(axis='y', rotation=0, labelsize=10)

    # Cuadrícula
    ax.grid(axis='x', linestyle='--', alpha=0.35)
    ax.grid(axis='y', visible=False)

    sns.despine(left=True, bottom=True)

    # Fuente y autoría
    fig.text(
        0.06,
        0.015,
        'Fuente: INE · IPC y EPF · Elaboración propia',
        ha='left',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.94,
        0.015,
        AUTHOR_NAME,
        ha='right',
        fontsize=9,
        color='#59636E'
    )

    # Ajustamos los márgenes
    fig.subplots_adjust(
        left=0.25,
        right=0.95,
        top=0.87,
        bottom=0.13
    )

    # Guardamos el ranking de contribución de los grupos
    _guardar_figura(
        fig,
        'ipc_epf_ranking_contribucion_grupos.png'
    )

    plt.show()


def plot_ipc_epf_group_evolution(evolucion_grupos, grupos_seleccionados):

    # Definimos el número de grupos y los años
    n_grupos = len(grupos_seleccionados)
    anios = sorted(evolucion_grupos['ano'].dropna().unique())

    # Creamos la figura
    fig, axes = plt.subplots(
        nrows=n_grupos,
        ncols=2,
        figsize=(15, 2.7 * n_grupos),
        sharex=True,
        squeeze=False,
        layout='constrained'
    )

    fig.patch.set_facecolor('white')

    for ax in axes.flat:
        ax.set_facecolor('white')

    # Título general
    fig.suptitle(
        'Evolución del peso del gasto y la inflación por grupos de consumo',
        fontsize=19,
        fontweight='bold'
    )

    fig.text(
        0.5,
        0.945,
        'Evolución anual del peso en el gasto y de la inflación de cada grupo · 2016-2025',
        ha='center',
        va='top',
        fontsize=11,
        color='#59636E'
    )

    # Leyenda común
    leyenda_elementos = [
        Line2D(
            [0], [0],
            color='#1f77b4',
            marker='o',
            linewidth=2.2,
            label='Peso en el gasto (%)'
        ),
        Line2D(
            [0], [0],
            color='#d62728',
            marker='o',
            linewidth=2.2,
            label='Inflación anual (%)'
        ),
        Line2D(
            [0], [0],
            color='#475569',
            linewidth=1.2,
            linestyle='--',
            label='Referencia inflación 0 %'
        )
    ]

    fig.legend(
        handles=leyenda_elementos,
        loc='outside lower center',
        ncol=3,
        frameon=False,
        fontsize=11
    )

    # Representamos cada grupo de consumo
    for i, grupo in enumerate(grupos_seleccionados):

        datos = (
            evolucion_grupos.loc[
                evolucion_grupos['grupos_nombre'] == grupo
            ]
            .sort_values('ano')
        )

        ax_peso = axes[i, 0]
        ax_inf = axes[i, 1]

        if datos.empty:
            ax_peso.set_visible(False)
            ax_inf.set_visible(False)
            continue

        # ----------------------------------------------------
        # Gráfico izquierdo: peso del gasto
        # ----------------------------------------------------

        ax_peso.plot(
            datos['ano'],
            datos['peso_gasto'],
            marker='o',
            color='#1f77b4',
            markersize=5,
            linewidth=2
        )

        ax_peso.set_title(
            grupo,
            fontsize=11,
            fontweight='bold',
            loc='left',
            pad=6
        )

        ax_peso.set_ylabel('Peso (%)', fontsize=9.5)

        # ----------------------------------------------------
        # Gráfico derecho: inflación anual
        # ----------------------------------------------------

        ax_inf.plot(
            datos['ano'],
            datos['inflacion_grupo'],
            marker='o',
            markersize=5,
            color='#d62728',
            linewidth=2
        )

        ax_inf.axhline(
            0,
            color='#475569',
            linewidth=1,
            linestyle='--',
            alpha=0.7
        )

        ax_inf.set_title(
            grupo,
            fontsize=11,
            fontweight='bold',
            loc='left',
            pad=6
        )

        ax_inf.set_ylabel('Inflación (%)', fontsize=9.5)

        # ----------------------------------------------------
        # Configuración de ambos ejes
        # ----------------------------------------------------

        for ax in (ax_peso, ax_inf):

            ax.grid(
                True,
                linestyle='--',
                alpha=0.35
            )

            ax.margins(y=0.2)
            ax.tick_params(axis='y', labelsize=9)

        # Anotamos el último valor de cada serie
        ax_peso.annotate(
            f"{datos['peso_gasto'].iloc[-1]:.1f}%",
            (
                datos['ano'].iloc[-1],
                datos['peso_gasto'].iloc[-1]
            ),
            textcoords='offset points',
            xytext=(0, 8),
            ha='center',
            fontsize=8.5,
            color='#1f77b4'
        )

        ax_inf.annotate(
            f"{datos['inflacion_grupo'].iloc[-1]:.1f}%",
            (
                datos['ano'].iloc[-1],
                datos['inflacion_grupo'].iloc[-1]
            ),
            textcoords='offset points',
            xytext=(0, 8),
            ha='center',
            fontsize=8.5,
            color='#d62728'
        )

    # Formato de los ejes Y
    for ax in axes.flat:
        ax.yaxis.set_major_formatter(
            FormatStrFormatter('%.1f')
        )

    # Eje X: mostramos todos los años en la última fila
    for ax in axes[-1, :]:

        ax.set_xticks(anios)

        ax.set_xticklabels(
            [str(int(a)) for a in anios],
            fontsize=9.5
        )

        ax.set_xlabel(
            'Año',
            fontsize=10.5,
            fontweight='bold'
        )

    # Ampliamos el eje X para facilitar la lectura de las anotaciones finales
    for ax in axes.flat:
        ax.set_xlim(min(anios) - 0.4, max(anios) + 0.6)

    sns.despine()

    # Fuente y autoría
    fig.text(
        0.01,
        0.012,
        'Fuente: INE · IPC y EPF · Elaboración propia',
        ha='left',
        va='bottom',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.99,
        0.012,
        AUTHOR_NAME,
        ha='right',
        va='bottom',
        fontsize=9,
        color='#59636E'
    )

    # Ajustamos el espacio de la figura
    fig.get_layout_engine().set(
        h_pad=0.08,
        w_pad=0.06,
        rect=(0, 0.04, 1, 0.89)
    )

    # Guardamos la evolución del peso del gasto y la inflación
    _guardar_figura(
        fig,
        'ipc_epf_evolucion_peso_gasto_inflacion.png'
    )

    plt.show()