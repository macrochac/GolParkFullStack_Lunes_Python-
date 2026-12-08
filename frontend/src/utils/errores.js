export function mensajeDeError(error) {
  if (!error.response) {
    return "No pudimos conectar con el servidor. Intenta más tarde.";
  }
  const estado = error.response.status;
  if (estado === 404) {
    return error.response.data?.detail
    ?? "Ese turno no existe.";
  }
  if (estado === 409) {
    return error.response.data.detail;
  }
  return "Ocurrió un error inesperado. Intenta de nuevo.";
}