import os

base_dir = '/home/itschris/Proyectos/Trabajos/FrontEnd/Prueba Final/react_api/src'

files = {
    "components/Navbar.jsx": """import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { Building, Search } from 'lucide-react'

export default function Navbar() {
  const [busqueda, setBusqueda] = useState('')
  const navigate = useNavigate()

  const handleSearch = (e) => {
    e.preventDefault()
    navigate(`/ver?q=${encodeURIComponent(busqueda)}`)
  }

  return (
    <nav className="navbar navbar-expand-lg navbar-dark bg-primary shadow-sm sticky-top">
      <div className="container">
        <Link className="navbar-brand d-flex align-items-center fw-bold" to="/">
          <Building className="me-2" size={24} />
          PropiedadChile
        </Link>
        <button className="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
          <span className="navbar-toggler-icon"></span>
        </button>
        <div className="collapse navbar-collapse" id="navbarNav">
          {/* Requisito: Navbar con búsqueda */}
          <form className="d-flex mx-lg-4 my-2 my-lg-0 flex-grow-1" onSubmit={handleSearch} style={{maxWidth: '400px'}}>
            <div className="input-group">
              <input 
                type="text" 
                className="form-control border-0 bg-light" 
                placeholder="Buscar propiedades..." 
                value={busqueda}
                onChange={(e) => setBusqueda(e.target.value)}
              />
              <button className="btn btn-light text-primary" type="submit">
                <Search size={18} />
              </button>
            </div>
          </form>

          <ul className="navbar-nav ms-auto">
            <li className="nav-item">
              <Link className="nav-link" to="/ver">Ver Propiedades</Link>
            </li>
            <li className="nav-item">
              <Link className="nav-link btn btn-light text-primary ms-lg-3 px-3 fw-semibold rounded-pill" to="/agregar">
                Publicar Propiedad
              </Link>
            </li>
          </ul>
        </div>
      </div>
    </nav>
  )
}
""",
    "pages/VerPropiedades.jsx": """// Creado por Benjamín (READ)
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
              <div className="col-12 col-md-6 col-lg-4" key={prop.id}>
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
"""
}

for filepath, content in files.items():
    full_path = os.path.join(base_dir, filepath)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Navbar and VerPropiedades successfully generated.")
