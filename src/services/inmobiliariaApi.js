// Trabajo en Equipo: Configuración de la API (Christopher, Benjamín, Eduardo)
const BASE_URL = 'https://apiclases.inacode.cl/inmobiliaria'

export async function getPropiedades() {
  const res = await fetch(BASE_URL)
  if (!res.ok) throw new Error('Error al obtener propiedades')
  const data = await res.json()
  return data.datos || []
}

export async function getPropiedad(id) {
  const res = await fetch(`${BASE_URL}/${id}`)
  if (!res.ok) throw new Error('Propiedad no encontrada')
  const data = await res.json()
  return data.datos || data
}

export async function crearPropiedad(propiedad) {
  const res = await fetch(BASE_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(propiedad),
  })
  if (!res.ok) throw new Error('Error al crear propiedad')
  return res.json()
}

export async function actualizarPropiedad(id, datosActualizados) {
  const res = await fetch(`${BASE_URL}/${id}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(datosActualizados),
  })
  if (!res.ok) throw new Error('Error al actualizar propiedad')
  return res.json()
}

export async function eliminarPropiedad(id) {
  const res = await fetch(`${BASE_URL}/${id}`, {
    method: 'DELETE',
  })
  if (!res.ok) throw new Error('Error al eliminar propiedad')
  return res.json()
}
