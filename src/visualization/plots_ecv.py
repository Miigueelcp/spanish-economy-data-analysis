import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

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


def _plot_ecv_income_series(
    data,
    columna,
    titulo,
    color,
    limite_inferior,
    limite_superior):
    """
    Representa la evolución de una serie de renta neta media por
    unidad de consumo.
    """

    data = data.sort_values('ano').reset_index(drop=True)

    anios = data['ano'].astype(int).to_numpy()
    rentas = data[columna].to_numpy(dtype=float)

    # Identificamos el primer y último valor
    fila_inicio = data.iloc[0]
    fila_final = data.iloc[-1]

    renta_inicio = fila_inicio[columna]
    renta_final = fila_final[columna]

    anio_inicio = int(fila_inicio['ano'])
    anio_final = int(fila_final['ano'])

    # Calculamos el crecimiento nominal acumulado
    crecimiento = (renta_final / renta_inicio - 1) * 100

    # Función para formatear importes en euros
    def formato_euros(valor, posicion):
        return f"{valor:,.0f} €".replace(',', '.')

    # Creamos la figura
    fig, ax = plt.subplots(figsize=(16, 8))

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    # Sombreado bajo la curva
    ax.fill_between(
        anios,
        rentas,
        limite_inferior,
        color=color,
        alpha=0.10,
        zorder=1
    )

    # Dibujamos la línea principal
    ax.plot(
        anios,
        rentas,
        color=color,
        linewidth=3.2,
        marker='o',
        markersize=7,
        markerfacecolor='white',
        markeredgecolor=color,
        markeredgewidth=2,
        zorder=3
    )

    # Identificamos el valor mínimo
    fila_min = data.loc[data[columna].idxmin()]

    anio_min = int(fila_min['ano'])
    renta_minima = fila_min[columna]

    # Añadimos las etiquetas de los valores anuales
    for posicion, (_, fila) in enumerate(data.iterrows()):

        # Los extremos y el mínimo tienen anotaciones propias
        if int(fila['ano']) in (anio_inicio, anio_final, anio_min):
            continue

        # Alternamos las etiquetas para evitar solapamientos
        desplazamiento = 14 if posicion % 2 == 0 else -18

        if int(fila['ano']) in (anio_min - 1, anio_min + 1):
            desplazamiento = 16

        alineacion_v = 'bottom' if desplazamiento > 0 else 'top'

        ax.annotate(
            f"{fila[columna]:,.0f} €".replace(',', '.'),
            xy=(fila['ano'], fila[columna]),
            textcoords='offset points',
            xytext=(0, desplazamiento),
            ha='center',
            va=alineacion_v,
            fontsize=8.5,
            color='#334155',
            bbox=dict(
                boxstyle='round,pad=0.2',
                facecolor='white',
                edgecolor='none',
                alpha=0.75
            ),
            zorder=4
        )

    # Destacamos el primer año
    ax.scatter(
        anio_inicio,
        renta_inicio,
        color='#D28B36',
        edgecolor='white',
        linewidth=1.3,
        s=120,
        zorder=5
    )

    # Destacamos el último año
    ax.scatter(
        anio_final,
        renta_final,
        color='#2B806A',
        edgecolor='white',
        linewidth=1.3,
        s=125,
        zorder=5
    )

    # Destacamos el mínimo
    ax.scatter(
        anio_min,
        renta_minima,
        color='#C45145',
        edgecolor='white',
        linewidth=1.3,
        s=120,
        zorder=5
    )

    # Anotación del mínimo
    ax.annotate(
        f'Mínimo ({anio_min})\n{formato_euros(renta_minima, None)}',
        xy=(anio_min, renta_minima),
        xytext=(0, -23),
        textcoords='offset points',
        ha='center',
        va='top',
        fontsize=9.5,
        fontweight='bold',
        color='#A83F35',
        bbox=dict(
            boxstyle='round,pad=0.4',
            facecolor='white',
            edgecolor='#C45145',
            alpha=0.97
        )
    )

    # Anotación del primer año
    ax.annotate(
        f"{anio_inicio}\n{formato_euros(renta_inicio, None)}",
        xy=(anio_inicio, renta_inicio),
        xytext=(8, -25),
        textcoords='offset points',
        ha='left',
        va='top',
        fontsize=10,
        fontweight='bold',
        color='#99601C',
        bbox=dict(
            boxstyle='round,pad=0.45',
            facecolor='white',
            edgecolor='#D28B36',
            alpha=0.97
        )
    )

    # Anotación del último año
    ax.annotate(
        f"{anio_final}\n{formato_euros(renta_final, None)}",
        xy=(anio_final, renta_final),
        xytext=(-12, 15),
        textcoords='offset points',
        ha='right',
        va='bottom',
        fontsize=10,
        fontweight='bold',
        color=color,
        bbox=dict(
            boxstyle='round,pad=0.45',
            facecolor='white',
            edgecolor=color,
            alpha=0.97
        )
    )

    # Incremento nominal acumulado
    ax.text(
        0.03,
        0.95,
        f'Incremento nominal: {crecimiento:+.1f}%'.replace('.', ','),
        transform=ax.transAxes,
        ha='left',
        va='top',
        fontsize=11,
        fontweight='bold',
        color=color,
        bbox=dict(
            boxstyle='round,pad=0.5',
            facecolor='#F4F7FA',
            edgecolor='none'
        )
    )

    # Título y subtítulo
    fig.suptitle(
        titulo,
        fontsize=19,
        fontweight='bold',
        y=0.96
    )

    ax.set_title(
        f'España · {anio_inicio}-{anio_final} · Importes en euros corrientes',
        fontsize=11,
        color='#59636E',
        pad=18
    )

    # Etiquetas de los ejes
    ax.set_xlabel('Año', fontsize=12, labelpad=12)

    ax.set_ylabel(
        'Renta neta media (€ por unidad de consumo)',
        fontsize=12,
        labelpad=12
    )

    # Eje X: años alternos
    anios_ticks = [
        a for a in anios
        if a % 2 == 0 or a in (anio_inicio, anio_final)
    ]

    ax.set_xticks(anios_ticks)
    ax.tick_params(axis='x', rotation=0, labelsize=10)
    ax.tick_params(axis='y', labelsize=10)

    # Formato del eje Y
    ax.yaxis.set_major_locator(MaxNLocator(nbins=7))
    ax.yaxis.set_major_formatter(FuncFormatter(formato_euros))

    # Límites comunes para ambos gráficos
    ax.set_ylim(limite_inferior, limite_superior)
    ax.set_xlim(anios.min() - 0.5, anios.max() + 0.5)

    # Cuadrícula
    ax.grid(axis='y', linestyle='--', linewidth=0.7, alpha=0.35)
    ax.grid(axis='x', visible=False)

    sns.despine(ax=ax)

    # Fuente y autoría
    fig.text(
        0.06,
        0.025,
        'Fuente: INE · Encuesta de Condiciones de Vida · Elaboración propia',
        ha='left',
        fontsize=9.5,
        color='#59636E'
    )

    fig.text(
        0.94,
        0.025,
        AUTHOR_NAME,
        ha='right',
        fontsize=9.5,
        color='#59636E'
    )

    # Nota metodológica
    fig.text(
        0.5,
        0.075,
        'Nota: importes en euros corrientes, sin ajustar por inflación.',
        ha='center',
        fontsize=9.5,
        color='#59636E'
    )

    # Ajustamos los márgenes
    fig.subplots_adjust(
        left=0.11,
        right=0.96,
        top=0.84,
        bottom=0.20
    )

    
    # Guardamos el gráfico antes de mostrarlo
    _guardar_figura(
        fig,
        f'ecv_evolucion_{columna}.png'
    )

    plt.show()


def plot_ecv_income_evolution(
    media_nacional_consumo,
    media_nacional_consumo_alquiler):
    """
    Representa la evolución de la renta neta media por unidad
    de consumo con y sin alquiler imputado.
    """

    # Reunimos los valores para establecer límites comunes
    valores_renta = np.concatenate([
        media_nacional_consumo['renta_consumo'].to_numpy(dtype=float),
        media_nacional_consumo_alquiler['renta_consumo_alquiler'].to_numpy(dtype=float)
    ])

    renta_min = np.nanmin(valores_renta)
    renta_max = np.nanmax(valores_renta)

    rango = renta_max - renta_min

    margen_superior = max(rango * 0.12, 500)
    margen_inferior = max(rango * 0.25, 1200)

    limite_inferior = renta_min - margen_inferior
    limite_superior = renta_max + margen_superior

    # Gráfico sin alquiler imputado
    _plot_ecv_income_series(
        data=media_nacional_consumo,
        columna='renta_consumo',
        titulo='Evolución de la renta neta media por unidad de consumo sin alquiler imputado',
        color='#245A81',
        limite_inferior=limite_inferior,
        limite_superior=limite_superior
    )

    # Gráfico con alquiler imputado
    _plot_ecv_income_series(
        data=media_nacional_consumo_alquiler,
        columna='renta_consumo_alquiler',
        titulo='Evolución de la renta neta media por unidad de consumo con alquiler imputado',
        color='#2B806A',
        limite_inferior=limite_inferior,
        limite_superior=limite_superior
    )

def _plot_ecv_person_income(data, columna, titulo):

    fig, ax = plt.subplots(figsize=(16, 7))

    # Gráfico de líneas
    sns.lineplot(
        data=data,
        x='ano',
        y=columna,
        marker='o',
        markersize=7,
        linewidth=2.5,
        color='#245A81',
        errorbar=None,
        ax=ax
    )

    # Título y etiquetas
    ax.set_title(
        titulo,
        fontsize=20,
        fontweight='bold',
        pad=15
    )

    ax.set_xlabel('Año', fontsize=12, labelpad=10)
    ax.set_ylabel('Renta media (€)', fontsize=12, labelpad=10)

    # Aseguramos que el eje X muestre años enteros
    eje_x_anios = np.sort(data['ano'].unique())

    ax.set_xticks(eje_x_anios)
    ax.tick_params(
        axis='x',
        rotation=45,
        labelsize=11
    )

    # Cuadrícula
    ax.grid(axis='y', linestyle='--', alpha=0.3)
    ax.set_axisbelow(True)

    # Fuente y autoría
    fig.text(
        0.01,
        0.015,
        'Fuente: INE · Encuesta de Condiciones de Vida · Elaboración propia',
        fontsize=9,
        color='#59636E'
    )

    fig.text(
        0.99,
        0.015,
        AUTHOR_NAME,
        fontsize=9,
        color='#59636E',
        ha='right'
    )

    
    plt.tight_layout(rect=[0, 0.04, 1, 1])

    # Guardamos el gráfico antes de mostrarlo
    _guardar_figura(
        fig,
        f'ecv_evolucion_persona_{columna}.png'
    )

    plt.show()



def plot_ecv_person_income_evolution(
    media_nacional_persona,
    media_nacional_persona_alquiler):
    """
    Representa la evolución de la renta neta media anual por persona,
    con y sin alquiler imputado.
    """

    # Gráfico sin alquiler imputado
    _plot_ecv_person_income(
        data=media_nacional_persona,
        columna='renta_persona',
        titulo='Evolución de la renta neta media por persona sin alquiler imputado (2008-2025)'
    )

    # Gráfico con alquiler imputado
    _plot_ecv_person_income(
        data=media_nacional_persona_alquiler,
        columna='renta_persona_alquiler',
        titulo='Evolución de la renta neta media por persona con alquiler imputado (2008-2025)'
    )



def plot_ecv_ccaa_income_evolution(
    matriz_consumo_ccaa,
    matriz_consumo_ccaa_alquiler):
    """
    Representa la evolución de la renta neta media por unidad de consumo
    en las CCAA, con y sin alquiler imputado.
    """

    # Calculamos una escala de color común para ambos mapas
    valores = np.concatenate([
        matriz_consumo_ccaa.to_numpy().ravel(),
        matriz_consumo_ccaa_alquiler.to_numpy().ravel()
    ])

    vmin = np.nanmin(valores)
    vmax = np.nanmax(valores)

    
    # Preparamos los dos mapas de calor
    mapas = [
        (
            matriz_consumo_ccaa,
            'Evolución de la renta neta media por unidad de consumo sin alquiler imputado en las CCAA (2008-2025)',
            'ecv_ccaa_sin_alquiler_imputado.png'
        ),
        (
            matriz_consumo_ccaa_alquiler,
            'Evolución de la renta neta media por unidad de consumo con alquiler imputado en las CCAA (2008-2025)',
            'ecv_ccaa_con_alquiler_imputado.png'
        )
    ]

    for matriz, titulo, nombre_archivo in mapas:


        fig, ax = plt.subplots(figsize=(16, 8))

        # Representamos el mapa de calor
        mapa = sns.heatmap(
            data=matriz,
            cmap='YlOrRd',
            vmin=vmin,
            vmax=vmax,
            linewidths=0.4,
            linecolor='white',
            cbar_kws={
                'label': 'Renta neta media (€ por unidad de consumo)'
            },
            ax=ax
        )

        # Formateamos la barra de color en euros
        formato_euros = FuncFormatter(
            lambda x, pos: f"{x:,.0f} €".replace(',', '.')
        )

        mapa.collections[0].colorbar.ax.yaxis.set_major_formatter(
            formato_euros
        )

        # Título y etiquetas
        ax.set_title(
            titulo,
            fontsize=18,
            fontweight='bold',
            pad=15
        )

        ax.set_xlabel('Año', fontsize=13, labelpad=11)
        ax.set_ylabel('Comunidad autónoma', fontsize=12, labelpad=11)

        ax.tick_params(axis='x', rotation=0, labelsize=9)
        ax.tick_params(axis='y', rotation=0, labelsize=10)

        sns.despine(ax=ax)

        # Fuente y autoría
        fig.text(
            0.01,
            0.015,
            'Fuente: INE · Encuesta de Condiciones de Vida · Elaboración propia',
            fontsize=9,
            color='#59636E'
        )

        fig.text(
            0.99,
            0.015,
            AUTHOR_NAME,
            fontsize=9,
            color='#59636E',
            ha='right'
        )

        
        plt.tight_layout(rect=[0, 0.04, 1, 1])

        # Guardamos el mapa de calor antes de mostrarlo
        _guardar_figura(fig, nombre_archivo)

        plt.show()
