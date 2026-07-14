// Creado por Christopher (CREATE)
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { crearPropiedad } from '../services/inmobiliariaApi'
import PropiedadForm from '../components/PropiedadForm'

export default function AgregarPropiedad() {
  const navigate = useNavigate()
  const [error, setError] = useState(null)

  const handleSubmit = async (datos) => {
    try {
      await crearPropiedad(datos)
      navigate('/ver')
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div className="container py-5">
      <div className="row justify-content-center">
        <div className="col-lg-8">
          <div className="card shadow border-0 rounded-4">
            <div className="card-header bg-primary text-white text-center py-3 rounded-top-4">
              <h2 className="mb-0 fs-4 fw-bold">🏠 Publicar Nueva Propiedad</h2>
              <small>Módulo Create - Por Christopher</small>
            </div>
            <div className="card-body p-4 p-md-5">
              {error && <div className="alert alert-danger">{error}</div>}
              <PropiedadForm onSubmit={handleSubmit} textoBoton="Crear Publicación" />
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
