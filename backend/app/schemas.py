from typing import Annotated

from pydantic import BaseModel, Field, FiniteFloat, StringConstraints


class LoteEntrada(BaseModel):
    cultivo: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=255)
    ]
    area_m2: FiniteFloat
    descripcion: Annotated[str, StringConstraints(max_length=4000)]
    cantidad_semillas: int = Field(gt=0, le=2_147_483_647, strict=True)


class Lote(LoteEntrada):
    id: int
