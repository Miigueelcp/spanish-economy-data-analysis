import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import seaborn as sns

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


def plot_ipc_ecv_correlation(matriz_corr_ipc_ecv):

    # Asignamos nombres legibles a las variables
    nombres_limpios = {
        'ano': 'Año',
        'inflacion_anual': 'Inflación anual (%)',
        'renta_persona': 'Renta por persona (€)',
        'renta_unidad_consumo': 'Renta por unidad de consumo (€)',
        'renta_persona_alquiler': 'Renta por persona con alquiler (€)',
        'renta_unidad_consumo_alquiler': 'Renta por unidad de consumo con alquiler (€)'
    }

    matriz_corr = matriz_corr_ipc_ecv.rename(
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
        'Relación entre el tiempo, la inflación y las rentas · 2008-2025',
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
    cbar.ax.tick_params(labelsize=8)

    cbar.set_label(
        'Correlación de Pearson',
        fontsize=10,
        color='#444444'
    )

    # Fuente y autoría
    fig.text(
        0.06,
        0.035,
        'Fuente: INE · IPC y ECV · Elaboración propia',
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
        'ipc_ecv_matriz_correlaciones.png'
    )

    plt.show()


def plot_ipc_ecv_metric_distributions(df_metricas):

    # Definimos los nombres legibles de las variables
    nombres_limpios = {
        'inflacion_anual': 'Inflación anual (%)',
        'renta_persona': 'Renta por persona (€)',
        'renta_unidad_consumo': 'Renta por unidad de consumo (€)',
        'renta_persona_alquiler': 'Renta por persona con alquiler (€)',
        'renta_unidad_consumo_alquiler': 'Renta por unidad de consumo con alquiler (€)'
    }

    variables_metricas = list(nombres_limpios.keys())

    # ========================================================
    # 1. HISTOGRAMAS Y CURVAS DE DENSIDAD
    # ========================================================

    fig1, axes1 = plt.subplots(
        nrows=3,
        ncols=2,
        figsize=(18, 12)
    )

    axes1 = axes1.flatten()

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
            'Densidad' if i % 2 == 0 else ''
        )

    # Eliminamos el sexto gráfico vacío
    fig1.delaxes(axes1[5])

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
        'Fuente: INE · IPC y ECV · Elaboración propia',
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

    fig1.tight_layout(
        rect=[0, 0.04, 1, 0.95],
        h_pad=4.0,
        w_pad=2.0
    )

        # Guardamos los histogramas y las curvas de densidad
    _guardar_figura(
        fig1,
        'ipc_ecv_distribucion_histogramas_kde.png'
    )

    plt.show()

    # ========================================================
    # 2. DIAGRAMAS DE CAJAS

    # ========================================================
    # 2. DIAGRAMAS DE CAJAS
    # ========================================================

    fig2, axes2 = plt.subplots(
        nrows=3,
        ncols=2,
        figsize=(18, 12)
    )

    axes2 = axes2.flatten()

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

    # Eliminamos el sexto gráfico vacío
    fig2.delaxes(axes2[5])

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
        'Fuente: INE · IPC y ECV · Elaboración propia',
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

    fig2.tight_layout(
        rect=[0, 0.04, 1, 0.95],
        h_pad=4.0,
        w_pad=2.0
    )

        # Guardamos los diagramas de cajas
    _guardar_figura(
        fig2,
        'ipc_ecv_distribucion_boxplots.png'
    )

    plt.show()


def plot_ipc_ecv_inflation_income_relation(
    df_relacion,
    resumen_correlaciones,
    grupos_seleccionados):

    # Preparamos las observaciones completas
    df_plot = df_relacion.dropna(
        subset=['inflacion_anual', 'crecimiento_renta']
    ).copy()

    # Limitamos los ejes a los percentiles 1-99
    x_min, x_max = df_plot['inflacion_anual'].quantile([0.01, 0.99])
    y_min, y_max = df_plot['crecimiento_renta'].quantile([0.01, 0.99])

    # Creamos la figura
    fig, axes = plt.subplots(
        2,
        3,
        figsize=(16, 9),
        sharex=True,
        sharey=True
    )

    axes = axes.flatten()

    for ax in axes:
        ax.set_facecolor('white')

    # Definimos una paleta fija, un color por grupo
    colores = dict(
        zip(
            grupos_seleccionados,
            sns.color_palette('tab10', len(grupos_seleccionados))
        )
    )

    # Creamos un diccionario con las correlaciones
    correlaciones = resumen_correlaciones.set_index(
        'grupos_nombre'
    ).to_dict('index')

    # Representamos cada grupo de consumo
    for ax, grupo in zip(axes, grupos_seleccionados):

        datos = df_plot.loc[
            df_plot['grupos_nombre'] == grupo
        ]

        color = colores[grupo]

        # Diagrama de dispersión
        ax.scatter(
            datos['inflacion_anual'],
            datos['crecimiento_renta'],
            s=28,
            color=color,
            alpha=0.45,
            edgecolor='none'
        )

        # Recta de regresión lineal con intervalo de confianza
        if (
            len(datos) >= 2
            and datos['inflacion_anual'].nunique() > 1
        ):
            sns.regplot(
                data=datos,
                x='inflacion_anual',
                y='crecimiento_renta',
                scatter=False,
                ci=95,
                color='#1f2937',
                line_kws={'linewidth': 2},
                ax=ax
            )

        # Recuperamos la correlación del grupo
        resultado = correlaciones[grupo]

        r = resultado['correlacion']
        p = resultado['p_valor']
        n = resultado['n']

        # Interpretación del valor p
        if np.isnan(p):
            significacion = 'no estimable'
            texto_r = 'r = N/A'
        else:
            significacion = (
                'significativa'
                if p < 0.05
                else 'no significativa'
            )
            texto_r = f'r = {r:.2f}'

        # Añadimos la información estadística
        ax.text(
            0.03,
            0.96,
            f'{texto_r} ({significacion})\nn = {n}',
            transform=ax.transAxes,
            va='top',
            fontsize=10,
            bbox=dict(
                boxstyle='round,pad=0.3',
                fc='white',
                ec='#cbd5e1',
                alpha=0.9
            )
        )

        # Líneas de referencia en cero
        ax.axhline(
            0,
            color='#475569',
            linewidth=0.8,
            linestyle='--',
            alpha=0.6
        )

        ax.axvline(
            0,
            color='#475569',
            linewidth=0.8,
            linestyle='--',
            alpha=0.6
        )

        # Título y configuración de los ejes
        ax.set_title(
            grupo,
            fontsize=12,
            fontweight='bold',
            color=color,
            loc='left'
        )

        ax.set_xlim(x_min, x_max)
        ax.set_ylim(y_min, y_max)

        ax.set_xlabel('')
        ax.set_ylabel('')

        ax.grid(
            True,
            linestyle='--',
            alpha=0.3
        )

        ax.tick_params(labelsize=9)

    # Etiquetas comunes de los ejes
    fig.supxlabel(
        'Inflación anual del grupo de consumo (%)',
        fontsize=12,
        fontweight='bold'
    )

    fig.supylabel(
        'Crecimiento anual de la renta por unidad de consumo (%)',
        fontsize=12,
        fontweight='bold'
    )

    # Título general
    fig.suptitle(
        'Inflación de los grupos de consumo y crecimiento de la renta',
        fontsize=19,
        fontweight='bold',
        y=0.99
    )

    fig.text(
        0.5,
        0.925,
        'Cada punto representa una combinación de CCAA y año · '
        '2008-2025 · Recta de tendencia con intervalo de confianza del 95 %',
        ha='center',
        fontsize=11,
        color='#59636E'
    )

    sns.despine()

    # Fuente y autoría
    fig.text(
        0.01,
        0.015,
        'Fuente: INE · IPC y ECV · Elaboración propia',
        ha='left',
        va='bottom',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.99,
        0.015,
        AUTHOR_NAME,
        ha='right',
        va='bottom',
        fontsize=9,
        color='#59636E'
    )

    # Ajustamos los márgenes
    fig.tight_layout(
        rect=[0.02, 0.02, 1, 0.91]
    )

        # Guardamos la relación entre inflación y crecimiento de la renta
    _guardar_figura(
        fig,
        'ipc_ecv_inflacion_crecimiento_renta.png'
    )

    plt.show()


def plot_ipc_ecv_national_purchasing_power(df_ipc_ecv_nacional):

    # Ordenamos los datos por año de referencia
    df_grafico = (
        df_ipc_ecv_nacional
        .sort_values('ano_referencia')
        .reset_index(drop=True)
    )

    # Definimos las series
    x = df_grafico['ano_referencia']
    nom = df_grafico['renta_unidad_consumo']
    real = df_grafico['renta_real']

    # Definimos los colores
    C_NOM = '#1f77b4'
    C_REAL = '#d62728'
    C_TXT = '#1F2328'
    C_SUAVE = '#59636E'

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(15, 7.8), dpi=110)

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Sombreado de la brecha entre renta nominal y real
    ax.fill_between(
        x,
        nom,
        real,
        color=C_REAL,
        alpha=0.07,
        linewidth=0
    )

    # Dibujamos las líneas
    for serie, color in [(nom, C_NOM), (real, C_REAL)]:

        ax.plot(
            x,
            serie,
            color=color,
            linewidth=2.8,
            marker='o',
            markersize=7,
            markerfacecolor='white',
            markeredgewidth=2,
            markeredgecolor=color,
            solid_capstyle='round',
            zorder=3
        )

    # Destacamos el último punto de la renta real
    ax.plot(
        x.iloc[-1],
        real.iloc[-1],
        'o',
        color=C_REAL,
        markersize=9,
        zorder=4
    )

    # --------------------------------------------------------
    # ANOTACIONES
    # --------------------------------------------------------

    # Identificamos el mínimo de la renta real
    i_min = real.idxmin()

    ax.annotate(
        f"Mínimo: {real.iloc[i_min]:,.0f} €".replace(',', '.'),
        xy=(x.iloc[i_min], real.iloc[i_min]),
        xytext=(x.iloc[i_min] + 0.6, real.iloc[i_min] - 1150),
        fontsize=10,
        color=C_TXT,
        fontweight='bold',
        arrowprops=dict(
            arrowstyle='-',
            color=C_SUAVE,
            lw=1
        ),
        zorder=5
    )

    # Estilo de las etiquetas
    bbox_etiqueta = dict(
        boxstyle='round,pad=0.2',
        facecolor='white',
        edgecolor='none',
        alpha=0.8
    )

    # Anotamos los valores de la renta nominal
    for i, (xi, yi) in enumerate(zip(x, nom)):

        if i % 2 == 0 or i == len(x) - 1:

            if xi == 2023:
                desplazamiento = (0, -16)
                color_etiqueta = C_NOM

            elif i == len(x) - 1:
                desplazamiento = (0, 12)
                color_etiqueta = C_TXT

            else:
                desplazamiento = (0, 10)
                color_etiqueta = C_NOM

            ax.annotate(
                f'{yi:,.0f} €'.replace(',', '.'),
                (xi, yi),
                textcoords='offset points',
                xytext=desplazamiento,
                ha='center',
                fontsize=7.5,
                fontweight='semibold',
                color=color_etiqueta,
                bbox=bbox_etiqueta,
                zorder=5
            )

    # Anotamos los valores de la renta real
    for i, (xi, yi) in enumerate(zip(x, real)):

        if i % 2 == 0 and i != len(x) - 1:

            if xi == x.iloc[i_min]:
                desplazamiento = (0, 10)

            elif xi == 2023:
                desplazamiento = (0, 10)

            else:
                desplazamiento = (0, -16)

            ax.annotate(
                f'{yi:,.0f} €'.replace(',', '.'),
                (xi, yi),
                textcoords='offset points',
                xytext=desplazamiento,
                ha='center',
                fontsize=7.5,
                fontweight='semibold',
                color=C_REAL,
                bbox=bbox_etiqueta,
                zorder=5
            )

    # Etiquetas directas al final de las líneas
    ax.text(
        x.iloc[-1] + 0.55,
        real.iloc[-1],
        'Renta real\n(euros de 2024)',
        color=C_REAL,
        fontsize=10.5,
        fontweight='bold',
        va='center',
        ha='left',
        clip_on=False
    )

    ax.text(
        x.iloc[0],
        nom.iloc[0] - 380,
        'Renta nominal',
        color=C_NOM,
        fontsize=10.5,
        fontweight='bold',
        va='top',
        ha='left'
    )

    # --------------------------------------------------------
    # VARIACIÓN REAL ACUMULADA
    # --------------------------------------------------------

    var = (real.iloc[-1] / real.iloc[0] - 1) * 100
    signo = '+' if var >= 0 else ''

    ax.text(
        0.02,
        0.95,
        f"Variación de la renta real {int(x.iloc[0])}-{int(x.iloc[-1])}: "
        f"{signo}{var:.1f}%".replace('.', ','),
        transform=ax.transAxes,
        fontsize=10.5,
        fontweight='bold',
        color=C_TXT,
        va='top',
        ha='left',
        zorder=5,
        bbox=dict(
            boxstyle='round,pad=0.45',
            fc='#F6F8FA',
            ec='#D0D7DE'
        )
    )

    # --------------------------------------------------------
    # TÍTULOS Y ETIQUETAS
    # --------------------------------------------------------

    fig.suptitle(
        'Evolución de la renta nominal y real por unidad de consumo',
        fontsize=20,
        fontweight='bold',
        color=C_TXT,
        x=0.06,
        ha='left',
        y=0.97
    )

    ax.set_title(
        f'Renta real expresada en euros constantes de 2024 · '
        f'{int(x.iloc[0])}-{int(x.iloc[-1])}',
        fontsize=11.5,
        color=C_SUAVE,
        loc='left',
        pad=14
    )

    ax.set_xlabel(
        'Año de referencia de los ingresos',
        fontsize=11,
        color=C_TXT,
        labelpad=10
    )

    ax.set_ylabel(
        'Renta por unidad de consumo (€)',
        fontsize=11,
        color=C_TXT,
        labelpad=10
    )

    # Formato de los ejes
    ax.set_xticks(x)
    ax.set_xlim(x.min() - 0.5, x.max() + 3.2)
    ax.set_ylim(14800, 24500)

    ax.yaxis.set_major_formatter(
        FuncFormatter(
            lambda v, _: f'{v:,.0f}'.replace(',', '.')
        )
    )

    ax.tick_params(
        axis='x',
        labelsize=10,
        rotation=0,
        length=0,
        colors=C_SUAVE
    )

    ax.tick_params(
        axis='y',
        labelsize=10,
        length=0,
        colors=C_SUAVE
    )

    # Cuadrícula
    ax.grid(
        axis='y',
        linestyle='-',
        color='#E5E8EB',
        linewidth=0.9
    )

    ax.set_axisbelow(True)

    sns.despine(left=True)
    ax.spines['bottom'].set_color('#D0D7DE')

    # Fuente y autoría
    fig.text(
        0.065,
        0.015,
        'Fuente: INE · IPC y ECV · Elaboración propia',
        ha='left',
        va='bottom',
        fontsize=9,
        color=C_SUAVE
    )

    fig.text(
        0.96,
        0.015,
        AUTHOR_NAME,
        ha='right',
        va='bottom',
        fontsize=9,
        color=C_SUAVE
    )

    # Ajustamos los márgenes
    fig.tight_layout(
        rect=[0.03, 0.06, 0.97, 0.92]
    )

        # Guardamos la evolución de la renta nominal y real
    _guardar_figura(
        fig,
        'ipc_ecv_poder_adquisitivo_sin_alquiler_imputado.png'
    )

    plt.show()


def plot_ipc_ecv_national_purchasing_power_alquiler(df_ipc_ecv_nacional):

    # Ordenamos los datos por año de referencia
    df_grafico = (
        df_ipc_ecv_nacional
        .sort_values('ano_referencia')
        .reset_index(drop=True)
    )

    # Definimos las series
    x = df_grafico['ano_referencia']
    nom_alq = df_grafico['renta_unidad_consumo_alquiler_imputado']
    real_alq = df_grafico['renta_real_alquiler']

    # Definimos los colores
    C_NOM = '#1f77b4'
    C_REAL = '#d62728'
    C_TXT = '#1F2328'
    C_SUAVE = '#59636E'

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(15, 7.8), dpi=110)

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Brecha entre renta nominal y real
    ax.fill_between(
        x,
        nom_alq,
        real_alq,
        color=C_REAL,
        alpha=0.07,
        linewidth=0
    )

    # Dibujamos las líneas
    for serie, color in [(nom_alq, C_NOM), (real_alq, C_REAL)]:

        ax.plot(
            x,
            serie,
            color=color,
            linewidth=2.8,
            marker='o',
            markersize=7,
            markerfacecolor='white',
            markeredgewidth=2,
            markeredgecolor=color,
            solid_capstyle='round',
            zorder=3
        )

    # Destacamos el último punto de la renta real
    ax.plot(
        x.iloc[-1],
        real_alq.iloc[-1],
        'o',
        color=C_REAL,
        markersize=9,
        zorder=4
    )

    # --------------------------------------------------------
    # ANOTACIONES
    # --------------------------------------------------------

    # Identificamos el mínimo de la renta real
    i_min = real_alq.idxmin()

    ax.annotate(
        f"Mínimo: {real_alq.iloc[i_min]:,.0f} €".replace(',', '.'),
        xy=(x.iloc[i_min], real_alq.iloc[i_min]),
        xytext=(12, -18),
        textcoords='offset points',
        fontsize=10,
        color=C_TXT,
        fontweight='bold',
        arrowprops=dict(
            arrowstyle='-',
            color=C_SUAVE,
            lw=1
        ),
        zorder=5
    )

    # Estilo de las etiquetas
    bbox_etiqueta = dict(
        boxstyle='round,pad=0.2',
        facecolor='white',
        edgecolor='none',
        alpha=0.85
    )

    # Anotamos los valores de la renta nominal
    for i, (xi, yi) in enumerate(zip(x, nom_alq)):

        if i % 2 == 0 or i == len(x) - 1:

            if xi in [2019, 2021, 2023]:
                desplazamiento = (0, -16)
                color_etiqueta = C_NOM

            elif i == len(x) - 1:
                desplazamiento = (0, 12)
                color_etiqueta = C_TXT

            else:
                desplazamiento = (0, 10)
                color_etiqueta = C_NOM

            ax.annotate(
                f'{yi:,.0f} €'.replace(',', '.'),
                (xi, yi),
                textcoords='offset points',
                xytext=desplazamiento,
                ha='center',
                fontsize=7.5,
                fontweight='semibold',
                color=color_etiqueta,
                bbox=bbox_etiqueta,
                zorder=5
            )

    # Anotamos los valores de la renta real
    for i, (xi, yi) in enumerate(zip(x, real_alq)):

        if i % 2 == 0 and i != len(x) - 1:

            # Evitamos duplicar la anotación del mínimo
            if i == i_min:
                continue

            if xi in [2019, 2021, 2023]:
                desplazamiento = (0, 10)
            else:
                desplazamiento = (0, -16)

            ax.annotate(
                f'{yi:,.0f} €'.replace(',', '.'),
                (xi, yi),
                textcoords='offset points',
                xytext=desplazamiento,
                ha='center',
                fontsize=7.5,
                fontweight='semibold',
                color=C_REAL,
                bbox=bbox_etiqueta,
                zorder=5
            )

    # Etiquetas directas al final de las líneas
    ax.text(
        x.iloc[-1] + 0.55,
        real_alq.iloc[-1],
        'Renta real\n(euros de 2024)',
        color=C_REAL,
        fontsize=10.5,
        fontweight='bold',
        va='center',
        ha='left',
        clip_on=False
    )

    ax.text(
        x.iloc[0],
        nom_alq.iloc[0] - 420,
        'Renta nominal',
        color=C_NOM,
        fontsize=10.5,
        fontweight='bold',
        va='top',
        ha='left'
    )

    # --------------------------------------------------------
    # VARIACIÓN REAL ACUMULADA
    # --------------------------------------------------------

    var_alq = (
        (real_alq.iloc[-1] / real_alq.iloc[0] - 1) * 100
    )

    signo = '+' if var_alq >= 0 else ''

    ax.text(
        0.02,
        0.95,
        f"Variación de la renta real {int(x.iloc[0])}-{int(x.iloc[-1])}: "
        f"{signo}{var_alq:.1f}%".replace('.', ','),
        transform=ax.transAxes,
        fontsize=10.5,
        fontweight='bold',
        color=C_TXT,
        va='top',
        ha='left',
        zorder=5,
        bbox=dict(
            boxstyle='round,pad=0.45',
            fc='#F6F8FA',
            ec='#D0D7DE'
        )
    )

    # --------------------------------------------------------
    # TÍTULOS Y ETIQUETAS
    # --------------------------------------------------------

    fig.suptitle(
        'Evolución de la renta nominal y real por unidad de consumo con alquiler imputado',
        fontsize=20,
        fontweight='bold',
        color=C_TXT,
        x=0.06,
        ha='left',
        y=0.97
    )

    ax.set_title(
        'Renta real expresada en euros constantes de 2024 · '
        f'{int(x.iloc[0])}-{int(x.iloc[-1])}',
        fontsize=11.5,
        color=C_SUAVE,
        loc='left',
        pad=14
    )

    ax.set_xlabel(
        'Año de referencia de los ingresos',
        fontsize=11,
        color=C_TXT,
        labelpad=10
    )

    ax.set_ylabel(
        'Renta por unidad de consumo con alquiler imputado (€)',
        fontsize=11,
        color=C_TXT,
        labelpad=10
    )

    # Formato de los ejes
    ax.set_xticks(x)
    ax.set_xlim(x.min() - 0.5, x.max() + 3.2)

    y_min = min(nom_alq.min(), real_alq.min()) - 1500
    y_max = max(nom_alq.max(), real_alq.max()) + 1800

    ax.set_ylim(y_min, y_max)

    ax.yaxis.set_major_formatter(
        FuncFormatter(
            lambda v, _: f'{v:,.0f}'.replace(',', '.')
        )
    )

    ax.tick_params(
        axis='x',
        labelsize=10,
        rotation=0,
        length=0,
        colors=C_SUAVE
    )

    ax.tick_params(
        axis='y',
        labelsize=10,
        length=0,
        colors=C_SUAVE
    )

    # Cuadrícula
    ax.grid(
        axis='y',
        linestyle='-',
        color='#E5E8EB',
        linewidth=0.9
    )

    ax.set_axisbelow(True)

    sns.despine(left=True)
    ax.spines['bottom'].set_color('#D0D7DE')

    # Fuente y autoría
    fig.text(
        0.065,
        0.015,
        'Fuente: INE · IPC y ECV · Elaboración propia',
        ha='left',
        va='bottom',
        fontsize=9,
        color=C_SUAVE
    )

    fig.text(
        0.96,
        0.015,
        AUTHOR_NAME,
        ha='right',
        va='bottom',
        fontsize=9,
        color=C_SUAVE
    )

    # Ajustamos los márgenes
    fig.tight_layout(
        rect=[0.03, 0.06, 0.97, 0.92]
    )

    # Guardamos la evolución de la renta nominal y real
    # incorporando el alquiler imputado
    _guardar_figura(
        fig,
        'ipc_ecv_poder_adquisitivo_con_alquiler_imputado.png'
    )

    plt.show()


def plot_ipc_ecv_real_income_inflation_relation(
    df_relacion_real,
    r,
    p):

    # Definimos las variables
    x = df_relacion_real['inflacion_general']
    y = df_relacion_real['crecimiento_renta_real']

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(13, 8), dpi=110)

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # --------------------------------------------------------
    # DIAGRAMA DE DISPERSIÓN
    # --------------------------------------------------------

    sns.scatterplot(
        data=df_relacion_real,
        x='inflacion_general',
        y='crecimiento_renta_real',
        color='#2878B5',
        s=85,
        alpha=0.8,
        edgecolor='white',
        linewidth=0.8,
        ax=ax
    )

    # Línea de tendencia con intervalo de confianza
    sns.regplot(
        data=df_relacion_real,
        x='inflacion_general',
        y='crecimiento_renta_real',
        scatter=False,
        ci=95,
        color='#D95F02',
        line_kws={'linewidth': 2},
        ax=ax
    )

    # --------------------------------------------------------
    # ANOTACIONES DE LOS AÑOS
    # --------------------------------------------------------

    offsets_ano = {
        2009: (0, -14),
        2014: (7, -2),
        2015: (-6, -12),
        2020: (-8, 8),
        2022: (-6, 8),
        2024: (-6, 6)
    }

    for _, fila in df_relacion_real.iterrows():

        ano = int(fila['ano_referencia'])
        dx, dy = offsets_ano.get(ano, (5, 6))

        if ano in [2015, 2024]:
            ha_val = 'right'
        elif ano == 2022:
            ha_val = 'center'
        else:
            ha_val = 'left'

        ax.annotate(
            str(ano),
            (fila['inflacion_general'], fila['crecimiento_renta_real']),
            textcoords='offset points',
            xytext=(dx, dy),
            ha=ha_val,
            fontsize=8.5,
            color='#475569',
            bbox=dict(
                boxstyle='round,pad=0.15',
                facecolor='white',
                edgecolor='none',
                alpha=0.75
            ),
            zorder=5
        )

    # --------------------------------------------------------
    # CONFIGURACIÓN DE LOS EJES
    # --------------------------------------------------------

    # Márgenes para evitar que los puntos y etiquetas queden pegados
    ax.set_xlim(
        x.min() - 0.8,
        x.max() + 0.8
    )

    ax.set_ylim(-10, 6.2)

    # Líneas de referencia en cero
    ax.axhline(
        0,
        color='#475569',
        linewidth=1,
        linestyle='--',
        alpha=0.6
    )

    ax.axvline(
        0,
        color='#475569',
        linewidth=1,
        linestyle='--',
        alpha=0.6
    )

    # --------------------------------------------------------
    # CORRELACIÓN DE PEARSON
    # --------------------------------------------------------

    if p < 0.05:
        significacion = 'p < 0,05'
    else:
        significacion = 'p ≥ 0,05'

    ax.text(
        0.97,
        0.05,
        f'Correlación de Pearson: r = {r:.2f}\n'
        f'{significacion} · n = {len(df_relacion_real)}'.replace('.', ','),
        transform=ax.transAxes,
        ha='right',
        va='bottom',
        fontsize=10,
        fontweight='bold',
        color='#1F2328',
        bbox=dict(
            boxstyle='round,pad=0.45',
            fc='white',
            ec='#D0D7DE',
            alpha=0.95
        ),
        zorder=6
    )

    # --------------------------------------------------------
    # TÍTULOS Y ETIQUETAS
    # --------------------------------------------------------

    anio_inicio = int(df_relacion_real['ano_referencia'].min())
    anio_final = int(df_relacion_real['ano_referencia'].max())

    fig.suptitle(
        'Inflación general y crecimiento de la renta real',
        fontsize=19,
        fontweight='bold',
        x=0.08,
        ha='left'
    )

    ax.set_title(
        'Relación entre la inflación y la evolución del poder adquisitivo · España',
        fontsize=11,
        color='#59636E',
        loc='left',
        pad=14
    )

    ax.set_xlabel(
        'Inflación general anual (%)',
        fontsize=11,
        fontweight='bold'
    )

    ax.set_ylabel(
        'Crecimiento anual de la renta real (%)',
        fontsize=11,
        fontweight='bold'
    )

    ax.grid(
        True,
        linestyle='--',
        alpha=0.3
    )

    sns.despine()

    # --------------------------------------------------------
    # FUENTE Y AUTORÍA
    # --------------------------------------------------------

    fig.text(
        0.01,
        0.015,
        'Fuente: INE · IPC y ECV · Elaboración propia',
        ha='left',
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

    # Ajustamos los márgenes
    fig.tight_layout(
        rect=[0.02, 0.05, 1, 0.94]
    )

    # Guardamos la relación entre inflación y crecimiento de la renta real
    _guardar_figura(
        fig,
        'ipc_ecv_inflacion_crecimiento_renta_real.png'
    )

    plt.show()