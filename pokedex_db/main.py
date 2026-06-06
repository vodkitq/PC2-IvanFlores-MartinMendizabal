from sqlmodel import SQLModel, Session
from database import engine
from seed import poblar_base_datos
import queries


def init_db() -> None:
    """Crea las tablas en la base de datos si no existen."""
    SQLModel.metadata.create_all(engine)


def main() -> None:
    print("=== INICIANDO SISTEMA POKÉDEX ===")
    
    # 1. Crear las tablas
    init_db()
    
    # 2. Poblar la base de datos
    poblar_base_datos()
    
    # 3. Ejecutar consultas
    with Session(engine) as session:
        print("\n--- EJECUTANDO CONSULTAS ---")
        
        print("\n1. Pokémon de alto nivel (>= 70):")
        for p in queries.pokemon_alto_nivel(session):
            apodo_str = f" ({p.apodo})" if p.apodo else ""
            print(f"   - {p.nombre}{apodo_str}: Nivel {p.nivel}")
            
        print("\n2. Campeones de la región Kanto:")
        for c in queries.campeones_por_region(session, "Kanto"):
            print(f"   - {c.nombre} ({c.insignias} insignias)")
            
        print("\n3. Pokémon shiny con apodo:")
        for nombre, apodo, nivel, entrenador in queries.shiny_con_apodo(session):
            print(f"   - {nombre} '{apodo}' (Nivel {nivel}) - Entrenador: {entrenador}")
            
        print("\n4. Promedio de nivel por entrenador:")
        for entrenador, promedio in queries.promedio_nivel_por_entrenador(session):
            print(f"   - {entrenador}: Nivel promedio {promedio}")
            
        print("\n5. Conteo de Pokémon por tipo:")
        for tipo, cantidad in queries.conteo_pokemon_por_tipo(session):
            print(f"   - {tipo}: {cantidad} Pokémon")
            
        print("\n6. Estadísticas de batallas por entrenador:")
        for entrenador, total, victorias, derrotas in queries.estadisticas_batallas(session):
            print(f"   - {entrenador}: {total} batallas ({victorias}V - {derrotas}D)")
            
        print("\n7. Región con mayor promedio de insignias:")
        region, promedio = queries.region_mas_insignias(session)
        print(f"   - {region}: {promedio} insignias en promedio")
            
        print("\n8. Consulta Libre (SQL Crudo) - Estadísticas de Equipo Activo:")
        resultados = queries.consulta_libre(session)
        for fila in resultados:
            print(f"   - Entrenador {fila['entrenador']}: Max Nivel {fila['nivel_maximo']}, "
                  f"Min Nivel {fila['nivel_minimo']}, Total HP: {fila['total_hp']}")
            
    print("\n=== EJECUCIÓN FINALIZADA ===")


if __name__ == "__main__":
    main()