// Creado por Eduardo (DELETE)
import { useState, useEffect } from 'react'
import { useNavigate, useParams, Link } from 'react-router-dom'
import { getPropiedad, eliminarPropiedad } from '../services/inmobiliariaApi'

export default function EliminarPropiedad() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [propiedad, setPropiedad] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    getPropiedad(id)
      .then(setPropiedad)
      .catch(err => setError(err.message))
  }, [id])

  const handleEliminar = async () => {
    if(window.confirm('¿Estás seguro de eliminar esta propiedad definitivamente?')) {
      try {
        await eliminarPropiedad(id)
        navigate('/ver')
      } catch (err) {
        setError(err.message)
      }
    }
  }

  if (error) return <div className="alert alert-danger m-5">{error}</div>
  if (!propiedad) return <div className="text-center p-5"><div className="spinner-border text-danger"></div></div>

  return (
    <div className="container py-5">
      <div className="card shadow border-danger rounded-4 mx-auto" style={{maxWidth: '500px'}}>
        <div className="card-header bg-danger text-white text-center py-3 rounded-top-4">
          <h2 className="mb-0 fs-5 fw-bold">⚠️ Eliminar Propiedad</h2>
          <small>Módulo Delete - Por Eduardo</small>
        </div>
        <div className="card-body text-center p-4">
          <p className="fs-5">¿Deseas eliminar la propiedad <strong>{propiedad.titulo}</strong>?</p>
          <p className="text-muted">Esta acción no se puede deshacer.</p>
          <div className="d-flex justify-content-center gap-3 mt-4">
            <Link to="/ver" className="btn btn-secondary px-4 rounded-pill">Cancelar</Link>
            <button onClick={handleEliminar} className="btn btn-danger px-4 rounded-pill">Sí, Eliminar</button>
          </div>
        </div>
      </div>
    </div>
  )
}
