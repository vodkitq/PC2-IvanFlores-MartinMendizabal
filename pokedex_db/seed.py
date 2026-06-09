from sqlmodel import Session, select
from models import (
    Batalla,
    Entrenador,
    Participacion,
    Pokemon,
    PokemonTipo,
    Region,
    Tipo,
)
from database import engine


def poblar_base_datos() -> None:
    with Session(engine) as session:
        # Validación de idempotencia
        if session.exec(select(Region)).first():
            print("La base de datos ya contiene datos. Saltando el poblado inicial.")
            return

        print("Poblando la base de datos con datos iniciales...")

        # 1. Regiones
        kanto = Region(nombre="Kanto", generacion=1, descripcion="La región original.")
        johto = Region(
            nombre="Johto", generacion=2, descripcion="Región vecina a Kanto."
        )
        hoenn = Region(
            nombre="Hoenn", generacion=3, descripcion="Región con mucha agua."
        )
        sinnoh = Region(nombre="Sinnoh", generacion=4, descripcion="Región montañosa.")
        session.add_all([kanto, johto, hoenn, sinnoh])
        session.commit()

        # 2. Tipos
        fuego = Tipo(nombre="Fuego", color_hex="#F08030")
        agua = Tipo(nombre="Agua", color_hex="#6890F0")
        electrico = Tipo(nombre="Eléctrico", color_hex="#F8D030")
        planta = Tipo(nombre="Planta", color_hex="#78C850")
        bicho = Tipo(nombre="Bicho", color_hex="#A8B820")
        volador = Tipo(nombre="Volador", color_hex="#A890F0")
        veneno = Tipo(nombre="Veneno", color_hex="#A040A0")
        tierra = Tipo(nombre="Tierra", color_hex="#E0C068")
        roca = Tipo(nombre="Roca", color_hex="#B8A038")

        session.add_all(
            [fuego, agua, electrico, planta, bicho, volador, veneno, tierra, roca]
        )
        session.commit()

        # 3. Entrenadores
        red = Entrenador(
            nombre="Red", edad=14, insignias=8, es_campeon=True, region_id=kanto.id
        )
        blue = Entrenador(
            nombre="Blue", edad=14, insignias=8, es_campeon=True, region_id=kanto.id
        )
        ash = Entrenador(
            nombre="Ash", edad=10, insignias=8, es_campeon=False, region_id=kanto.id
        )
        misty = Entrenador(
            nombre="Misty", edad=13, insignias=2, es_campeon=False, region_id=kanto.id
        )
        brock = Entrenador(
            nombre="Brock", edad=15, insignias=1, es_campeon=False, region_id=kanto.id
        )
        ethan = Entrenador(
            nombre="Ethan", edad=12, insignias=8, es_campeon=False, region_id=johto.id
        )
        may = Entrenador(
            nombre="May", edad=12, insignias=5, es_campeon=False, region_id=hoenn.id
        )
        dawn = Entrenador(
            nombre="Dawn", edad=11, insignias=3, es_campeon=False, region_id=sinnoh.id
        )
        session.add_all([red, blue, ash, misty, brock, ethan, may, dawn])
        session.commit()

        # 4. Pokémon
        pokemones = [
            Pokemon(
                nombre="Charizard",
                nivel=85,
                puntos_vida=250,
                es_shiny=True,
                apodo="Llamitas",
                entrenador_id=red.id,
            ),
            Pokemon(
                nombre="Blastoise", nivel=82, puntos_vida=240, entrenador_id=blue.id
            ),
            Pokemon(
                nombre="Pikachu",
                nivel=81,
                puntos_vida=200,
                apodo="Pika",
                entrenador_id=ash.id,
            ),
            Pokemon(
                nombre="Starmie", nivel=45, puntos_vida=130, entrenador_id=misty.id
            ),
            Pokemon(nombre="Onix", nivel=15, puntos_vida=80, entrenador_id=brock.id),
            Pokemon(
                nombre="Typhlosion", nivel=60, puntos_vida=180, entrenador_id=ethan.id
            ),
            Pokemon(nombre="Blaziken", nivel=55, puntos_vida=170, entrenador_id=may.id),
            Pokemon(nombre="Piplup", nivel=12, puntos_vida=40, entrenador_id=dawn.id),
            Pokemon(nombre="Bulbasaur", nivel=25, puntos_vida=80, entrenador_id=ash.id),
            Pokemon(nombre="Squirtle", nivel=24, puntos_vida=78, entrenador_id=ash.id),
            Pokemon(
                nombre="Gyarados",
                nivel=50,
                puntos_vida=190,
                es_shiny=True,
                entrenador_id=misty.id,
            ),
            Pokemon(nombre="Geodude", nivel=18, puntos_vida=60, entrenador_id=brock.id),
            Pokemon(nombre="Pidgeot", nivel=65, puntos_vida=160, entrenador_id=blue.id),
            Pokemon(nombre="Venusaur", nivel=84, puntos_vida=230, entrenador_id=red.id),
            Pokemon(nombre="Togepi", nivel=5, puntos_vida=20, entrenador_id=misty.id),
            Pokemon(nombre="Psyduck", nivel=30, puntos_vida=90, entrenador_id=misty.id),
            Pokemon(
                nombre="Heracross", nivel=40, puntos_vida=120, entrenador_id=ethan.id
            ),
            Pokemon(
                nombre="Beautifly", nivel=35, puntos_vida=100, entrenador_id=may.id
            ),
            Pokemon(
                nombre="Staraptor", nivel=48, puntos_vida=140, entrenador_id=dawn.id
            ),
            Pokemon(
                nombre="Pichu",
                nivel=8,
                puntos_vida=30,
                es_shiny=True,
                entrenador_id=red.id,
            ),
        ]
        session.add_all(pokemones)
        session.commit()

        # Asignar tipos
        session.add(PokemonTipo(pokemon_id=pokemones[0].id, tipo_id=fuego.id))
        session.add(PokemonTipo(pokemon_id=pokemones[0].id, tipo_id=volador.id))
        session.add(PokemonTipo(pokemon_id=pokemones[1].id, tipo_id=agua.id))
        session.add(PokemonTipo(pokemon_id=pokemones[2].id, tipo_id=electrico.id))
        session.add(PokemonTipo(pokemon_id=pokemones[3].id, tipo_id=agua.id))
        session.add(PokemonTipo(pokemon_id=pokemones[4].id, tipo_id=tierra.id))
        session.add(PokemonTipo(pokemon_id=pokemones[4].id, tipo_id=roca.id))
        session.add(PokemonTipo(pokemon_id=pokemones[5].id, tipo_id=fuego.id))
        session.add(PokemonTipo(pokemon_id=pokemones[6].id, tipo_id=fuego.id))
        session.add(PokemonTipo(pokemon_id=pokemones[7].id, tipo_id=agua.id))
        session.add(PokemonTipo(pokemon_id=pokemones[8].id, tipo_id=planta.id))
        session.add(PokemonTipo(pokemon_id=pokemones[8].id, tipo_id=veneno.id))
        session.add(PokemonTipo(pokemon_id=pokemones[9].id, tipo_id=agua.id))
        session.add(PokemonTipo(pokemon_id=pokemones[10].id, tipo_id=agua.id))
        session.add(PokemonTipo(pokemon_id=pokemones[10].id, tipo_id=volador.id))
        session.add(PokemonTipo(pokemon_id=pokemones[11].id, tipo_id=tierra.id))
        session.add(PokemonTipo(pokemon_id=pokemones[12].id, tipo_id=volador.id))
        session.add(PokemonTipo(pokemon_id=pokemones[13].id, tipo_id=planta.id))
        session.add(PokemonTipo(pokemon_id=pokemones[13].id, tipo_id=veneno.id))
        session.add(PokemonTipo(pokemon_id=pokemones[14].id, tipo_id=agua.id))
        session.add(PokemonTipo(pokemon_id=pokemones[15].id, tipo_id=agua.id))
        session.add(PokemonTipo(pokemon_id=pokemones[16].id, tipo_id=bicho.id))
        session.add(PokemonTipo(pokemon_id=pokemones[17].id, tipo_id=bicho.id))
        session.add(PokemonTipo(pokemon_id=pokemones[17].id, tipo_id=volador.id))
        session.add(PokemonTipo(pokemon_id=pokemones[18].id, tipo_id=volador.id))
        session.add(PokemonTipo(pokemon_id=pokemones[19].id, tipo_id=electrico.id))
        session.commit()

        # 5. Batallas
        batallas = [
            Batalla(
                fecha="2026-01-15", lugar="Meseta Añil", rondas=6, ganador_id=red.id
            ),
            Batalla(
                fecha="2026-02-20",
                lugar="Gimnasio Plateada",
                rondas=3,
                ganador_id=ash.id,
            ),
            Batalla(
                fecha="2026-03-10",
                lugar="Gimnasio Celeste",
                rondas=4,
                ganador_id=misty.id,
            ),
            Batalla(
                fecha="2026-04-05", lugar="Liga Johto", rondas=6, ganador_id=ethan.id
            ),
            Batalla(fecha="2026-05-12", lugar="Ruta 101", rondas=2, ganador_id=may.id),
            Batalla(
                fecha="2026-06-01", lugar="Gimnasio Verde", rondas=5, ganador_id=None
            ),
        ]
        session.add_all(batallas)
        session.commit()

        # 6. Participaciones
        participaciones = [
            Participacion(
                entrenador_id=red.id, batalla_id=batallas[0].id, resultado="victoria"
            ),
            Participacion(
                entrenador_id=blue.id, batalla_id=batallas[0].id, resultado="derrota"
            ),
            Participacion(
                entrenador_id=ash.id, batalla_id=batallas[1].id, resultado="victoria"
            ),
            Participacion(
                entrenador_id=brock.id, batalla_id=batallas[1].id, resultado="derrota"
            ),
            Participacion(
                entrenador_id=misty.id, batalla_id=batallas[2].id, resultado="victoria"
            ),
            Participacion(
                entrenador_id=ash.id, batalla_id=batallas[2].id, resultado="derrota"
            ),
            Participacion(
                entrenador_id=ethan.id, batalla_id=batallas[3].id, resultado="victoria"
            ),
            Participacion(
                entrenador_id=blue.id, batalla_id=batallas[3].id, resultado="derrota"
            ),
            Participacion(
                entrenador_id=may.id, batalla_id=batallas[4].id, resultado="victoria"
            ),
            Participacion(
                entrenador_id=dawn.id, batalla_id=batallas[4].id, resultado="derrota"
            ),
            Participacion(
                entrenador_id=red.id, batalla_id=batallas[5].id, resultado="empate"
            ),
            Participacion(
                entrenador_id=ash.id, batalla_id=batallas[5].id, resultado="empate"
            ),
        ]
        session.add_all(participaciones)
        session.commit()

        print("Base de datos poblada exitosamente.")
