from fastapi import APIRouter, HTTPException

from datos import buscar_turno, reservas
from modelos import Reserva, ReservaCrear
from itertools import count

router = APIRouter(prefix="/reservas", tags=["reservas"])
siguiente_reserva_id = count(1)

@router.get("", response_model=list[Reserva])
def listar_reservas():
    return reservas

@router.post("", response_model=Reserva, status_code=201)
def crear_reserva(datos: ReservaCrear):
    turno = buscar_turno(datos.turno_id)

    if not turno:
        raise HTTPException(status_code=404, detail="Ese turno no existe.")
    
    if not turno["disponible"]:
        raise HTTPException(status_code=409, detail="Ese turno ya está ocupado.")

    nueva_reserva = {
        "id": next(siguiente_reserva_id),
        "turno_id": datos.turno_id,
        "equipo": datos.equipo,
        "celular": datos.celular,
        "cancha": turno["cancha"],
        "hora": turno["hora"]
    }
    
    reservas.append(nueva_reserva)
    turno["disponible"] = False
    
    return nueva_reserva

@router.delete("/{reserva_id}", status_code=204)
def cancelar_reserva(reserva_id: int):
    reserva_encontrada = None

    for reserva in reservas:
        if reserva["id"] == reserva_id:
            reserva_encontrada = reserva
            turno = buscar_turno(reserva_encontrada["turno_id"])
            reservas.remove(reserva_encontrada)
            turno["disponible"] = True
            return

    raise HTTPException(status_code=404, detail="Esa reserva no existe.")
