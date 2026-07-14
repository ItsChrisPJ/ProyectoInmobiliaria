// Creado por Benjamín (READ)
import { useState, useEffect } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { getPropiedades } from '../services/inmobiliariaApi'
import PropiedadCard from '../components/PropiedadCard'

export default function VerPropiedades() {
  const [searchParams] = useSearchParams()
  const searchQuery = searchParams.get('q') || ''
  
  const [propiedades, setPropiedades] = useState([])
  const [error, setError] = useState(null)
  const [tipoFiltro, setTipoFiltro] = useState('')

  useEffect(() => {
    getPropiedades()
      .then(setPropiedades)
      .catch(err => setError(err.message))
  }, [])

  const propiedadesFiltradas = propiedades.filter(p => {
    const term = searchQuery.toLowerCase()
    const matchBusqueda = (p.titulo || '').toLowerCase().includes(term) || 
                          (p.ubicacion || '').toLowerCase().includes(term)
    const matchTipo = tipoFiltro ? p.tipo === tipoFiltro : true
    return matchBusqueda && matchTipo
  })

  return (
    <>
      {/* Hero Section */}
      <div className="bg-primary text-white text-center py-5 mb-5 shadow-sm">
        <div className="container py-4">
          <h1 className="display-4 fw-bold">Encuentra tu hogar ideal</h1>
          <p className="lead mb-4">Descubre miles de propiedades en venta y arriendo en todo Chile.</p>
          <Link to="/agregar" className="btn btn-light btn-lg rounded-pill px-5 fw-bold text-primary shadow-sm">
            Publicar una Propiedad
          </Link>
        </div>
      </div>

      <div className="container mb-5">
        <div className="text-center mb-4">
          <h2 className="fw-bold">Explorar Propiedades</h2>
          <p className="text-muted">Módulo Read - Por Benjamín</p>
        </div>

        {/* Filtros avanzados */}
        <div className="row justify-content-center mb-5">
          <div className="col-md-8">
            <div className="card shadow-sm border-0 rounded-pill p-2">
              <div className="d-flex flex-column flex-md-row gap-2 justify-content-center align-items-center">
                <span className="fw-bold text-muted ms-3">Filtro Avanzado:</span>
                <select 
                  className="form-select border-0 bg-light rounded-pill px-4 py-2" 
                  style={{maxWidth: '300px'}}
                  value={tipoFiltro}
                  onChange={e => setTipoFiltro(e.target.value)}
                >
                  <option value="">Todos los tipos de propiedad</option>
                  <option value="Casa">Casas</option>
                  <option value="Departamento">Departamentos</option>
                  <option value="Terreno">Terrenos</option>
                </select>
                {searchQuery && (
                  <span className="badge bg-primary rounded-pill p-2 ms-2">
                    Buscando: "{searchQuery}"
                  </span>
                )}
              </div>
            </div>
          </div>
        </div>

        {error && <div className="alert alert-danger">{error}</div>}
        
        {/* Grid de Propiedades */}
        <div className="row g-4">
          {propiedadesFiltradas.length > 0 ? (
            propiedadesFiltradas.map(prop => (
              <div className="col-12 col-md-6 col-lg-4" key={(prop._id || prop.id)}>
                <PropiedadCard propiedad={prop} />
              </div>
            ))
          ) : (
            <div className="col-12 text-center py-5">
              <p className="text-muted fs-5">No se encontraron propiedades que coincidan con tu búsqueda.</p>
            </div>
          )}
        </div>
      </div>
    </>
  )
}
