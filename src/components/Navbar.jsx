import { useState } from 'react'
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
    <nav className="navbar navbar-expand-lg bg-primary shadow-sm sticky-top" data-bs-theme="dark">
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
            <li className="nav-item d-flex align-items-center">
              <Link className="btn btn-light text-primary ms-lg-3 px-3 fw-semibold rounded-pill" to="/agregar">
                Publicar Propiedad
              </Link>
            </li>
          </ul>
        </div>
      </div>
    </nav>
  )
}
