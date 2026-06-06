from typing import List, Optional
from sqlmodel import Field, Relationship, SQLModel


class PokemonTipo(SQLModel, table=True):
    pokemon_id: Optional[int] = Field(
        default=None, foreign_key="pokemon.id", primary_key=True
    )
    tipo_id: Optional[int] = Field(
        default=None, foreign_key="tipo.id", primary_key=True
    )


class Participacion(SQLModel, table=True):
    entrenador_id: Optional[int] = Field(
        default=None, foreign_key="entrenador.id", primary_key=True
    )
    batalla_id: Optional[int] = Field(
        default=None, foreign_key="batalla.id", primary_key=True
    )
    resultado: str

    entrenador: "Entrenador" = Relationship(back_populates="participaciones")
    batalla: "Batalla" = Relationship(back_populates="participaciones")


class Region(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(unique=True, index=True)
    generacion: int
    descripcion: Optional[str] = None
    entrenadores: List["Entrenador"] = Relationship(back_populates="region")


class Tipo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(unique=True, index=True)
    color_hex: Optional[str] = None
    pokemones: List["Pokemon"] = Relationship(
        back_populates="tipos", link_model=PokemonTipo
    )


class Entrenador(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    edad: int
    insignias: int
    es_campeon: Optional[bool] = False
    region_id: Optional[int] = Field(default=None, foreign_key="region.id")

    region: Optional[Region] = Relationship(back_populates="entrenadores")
    pokemones: List["Pokemon"] = Relationship(back_populates="entrenador")
    participaciones: List[Participacion] = Relationship(back_populates="entrenador")
    batallas_ganadas: List["Batalla"] = Relationship(back_populates="ganador")


class Pokemon(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    nivel: int
    puntos_vida: int
    es_shiny: Optional[bool] = False
    apodo: Optional[str] = None
    entrenador_id: Optional[int] = Field(default=None, foreign_key="entrenador.id")

    entrenador: Optional[Entrenador] = Relationship(back_populates="pokemones")
    tipos: List[Tipo] = Relationship(back_populates="pokemones", link_model=PokemonTipo)


class Batalla(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    fecha: str
    lugar: str
    rondas: int
    ganador_id: Optional[int] = Field(default=None, foreign_key="entrenador.id")

    ganador: Optional[Entrenador] = Relationship(back_populates="batallas_ganadas")
    participaciones: List[Participacion] = Relationship(back_populates="batalla")
