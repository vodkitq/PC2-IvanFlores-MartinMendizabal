from typing import List, Tuple
from sqlalchemy import case, text
from sqlmodel import Session, func, select

from models import Entrenador, Participacion, Pokemon, PokemonTipo, Region, Tipo


def pokemon_alto_nivel(session: Session, umbral: int = 70) -> List[Pokemon]:
    """Retorna los Pokémon con nivel mayor o igual al umbral, ordenados de mayor a menor nivel."""
    stmt = (
        select(Pokemon)
        .where(Pokemon.nivel >= umbral)
        .order_by(Pokemon.nivel.desc())
    )
    return list(session.exec(stmt).all())


def campeones_por_region(session: Session, nombre_region: str) -> List[Entrenador]:
    """Retorna los entrenadores de una región específica que son campeones."""
    stmt = (
        select(Entrenador)
        .join(Region)
        .where(Region.nombre == nombre_region)
        .where(Entrenador.es_campeon == True)  # noqa: E712 (SQLModel requiere == True)
    )
    return list(session.exec(stmt).all())


def shiny_con_apodo(session: Session) -> List[Tuple[str, str, int, str]]:
    """Retorna nombre, apodo, nivel y nombre del entrenador de los Pokémon shiny con apodo."""
    stmt = (
        select(Pokemon.nombre, Pokemon.apodo, Pokemon.nivel, Entrenador.nombre)
        .join(Entrenador)
        .where(Pokemon.es_shiny == True)  # noqa: E712
        .where(Pokemon.apodo != None)     # noqa: E711
    )
    return list(session.exec(stmt).all())


def promedio_nivel_por_entrenador(session: Session) -> List[Tuple[str, float]]:
    """Retorna nombre del entrenador y promedio de nivel de sus Pokémon, ordenado de mayor a menor."""
    stmt = (
        select(Entrenador.nombre, func.round(func.avg(Pokemon.nivel), 2))
        .join(Pokemon)
        .group_by(Entrenador.id, Entrenador.nombre)
        .order_by(func.avg(Pokemon.nivel).desc())
    )
    return list(session.exec(stmt).all())


def conteo_pokemon_por_tipo(session: Session) -> List[Tuple[str, int]]:
    """Retorna el nombre de cada tipo y la cantidad de Pokémon asociados, ordenado de mayor a menor."""
    stmt = (
        select(Tipo.nombre, func.count(PokemonTipo.pokemon_id))
        .join(PokemonTipo, Tipo.id == PokemonTipo.tipo_id)
        .group_by(Tipo.id, Tipo.nombre)
        .order_by(func.count(PokemonTipo.pokemon_id).desc())
    )
    return list(session.exec(stmt).all())


def estadisticas_batallas(session: Session) -> List[Tuple[str, int, int, int]]:
    """Retorna el nombre del entrenador, total de batallas, victorias y derrotas."""
    stmt = (
        select(
            Entrenador.nombre,
            func.count(Participacion.batalla_id),
            func.sum(case((Participacion.resultado == "victoria", 1), else_=0)),
            func.sum(case((Participacion.resultado == "derrota", 1), else_=0)),
        )
        .join(Participacion)
        .group_by(Entrenador.id, Entrenador.nombre)
        .order_by(func.count(Participacion.batalla_id).desc())
    )
    return list(session.exec(stmt).all())


def region_mas_insignias(session: Session) -> Tuple[str, float]:
    """Retorna la región con mayor promedio de insignias y dicho promedio redondeado."""
    stmt = (
        select(Region.nombre, func.round(func.avg(Entrenador.insignias), 2))
        .join(Entrenador)
        .group_by(Region.id, Region.nombre)
        .order_by(func.avg(Entrenador.insignias).desc(), Region.nombre.asc())
        .limit(1)
    )
    # limit(1) asegura que traemos solo el primero. first() lo extrae de la lista.
    resultado = session.exec(stmt).first()
    return resultado if resultado else ("", 0.0)


def consulta_libre(session: Session) -> List[dict]:
    """
    Responde a la pregunta: ¿Cuál es el poder de combate acumulado (suma de vida) y el rango
    de niveles (máximo y mínimo) que maneja cada entrenador en su equipo Pokémon activo?
    
    Se utiliza SQL crudo porque calcular múltiples funciones de agregación (SUM, MAX, MIN)
    sobre una misma agrupación es altamente idiomático y eficiente en SQL clásico.
    """
    sql = text(
        '''
        SELECT 
            e.nombre as entrenador, 
            MAX(p.nivel) as nivel_maximo, 
            MIN(p.nivel) as nivel_minimo, 
            SUM(p.puntos_vida) as total_hp
        FROM entrenador e
        JOIN pokemon p ON e.id = p.entrenador_id
        GROUP BY e.id, e.nombre
        ORDER BY total_hp DESC;
        '''
    )
    # Ejecutamos, pedimos resultados como diccionarios (mappings) y convertimos a list[dict]
    resultados = session.exec(sql).mappings().all()
    return [dict(row) for row in resultados]