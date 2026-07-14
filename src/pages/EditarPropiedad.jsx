// Creado por Eduardo (UPDATE)
import { useState, useEffect } from 'react'
import { useNavigate, useParams } from 'react-router-dom'
import { getPropiedad, actualizarPropiedad } from '../services/inmobiliariaApi'
import PropiedadForm from '../components/PropiedadForm'

export default function EditarPropiedad() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [propiedad, setPropiedad] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    getPropiedad(id)
      .then(setPropiedad)
      .catch(err => setError(err.message))
  }, [id])

  const handleSubmit = async (datos) => {
    try {
      await actualizarPropiedad(id, datos)
      navigate('/ver')
    } catch (err) {
      setError(err.message)
    }
  }

  if (error) return <div className="alert alert-danger m-5">{error}</div>
  if (!propiedad) return <div className="text-center p-5"><div className="spinner-border text-primary"></div></div>

  return (
    <div className="container py-5">
      <div className="row justify-content-center">
        <div className="col-lg-8">
          <div className="card shadow border-0 rounded-4">
            <div className="card-header bg-warning text-dark text-center py-3 rounded-top-4">
              <h2 className="mb-0 fs-4 fw-bold">✏️ Editar Propiedad</h2>
              <small>Módulo Update - Por Eduardo</small>
            </div>
            <div className="card-body p-4 p-md-5">
              <PropiedadForm onSubmit={handleSubmit} valoresIniciales={propiedad} textoBoton="Guardar Cambios" />
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
