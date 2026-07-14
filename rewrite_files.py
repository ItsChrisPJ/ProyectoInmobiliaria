import os

base_dir = '/home/itschris/Proyectos/Trabajos/FrontEnd/Prueba Final/react_api/src'

files = {
    "main.jsx": """import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App.jsx'
import 'bootstrap/dist/css/bootstrap.min.css'
import 'bootstrap/dist/js/bootstrap.bundle.min.js'
import './index.css'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
""",
    "App.jsx": """import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import Navbar from './components/Navbar'
import Footer from './components/Footer'
import AgregarPropiedad from './pages/AgregarPropiedad'
import EditarPropiedad from './pages/EditarPropiedad'
import VerPropiedades from './pages/VerPropiedades'
import EliminarPropiedad from './pages/EliminarPropiedad'

export default function App() {
  return (
    <BrowserRouter>
      <div className="d-flex flex-column min-vh-100">
        <Navbar />
        <main className="flex-grow-1">
          <Routes>
            <Route path="/" element={<Navigate to="/ver" />} />
            <Route path="/ver" element={<VerPropiedades />} />
            <Route path="/agregar" element={<AgregarPropiedad />} />
            <Route path="/editar/:id" element={<EditarPropiedad />} />
            <Route path="/eliminar/:id" element={<EliminarPropiedad />} />
          </Routes>
        </main>
        <Footer />
      </div>
    </BrowserRouter>
  )
}
""",
    "services/inmobiliariaApi.js": """// Trabajo en Equipo: Configuración de la API (Christopher, Benjamín, Eduardo)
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
""",
    "components/Navbar.jsx": """import { Link } from 'react-router-dom'
import { Building } from 'lucide-react'

export default function Navbar() {
  return (
    <nav className="navbar navbar-expand-lg navbar-dark bg-primary shadow-sm sticky-top">
      <div className="container">
        <Link className="navbar-brand d-flex align-items-center fw-bold" to="/">
          <Building className="me-2" size={24} />
          PropiedadChile
        </Link>
        <button className="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-toggle="collapse" data-bs-target="#navbarNav">
          <span className="navbar-toggler-icon"></span>
        </button>
        <div className="collapse navbar-collapse" id="navbarNav">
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
    "components/Footer.jsx": """export default function Footer() {
  return (
    <footer className="bg-dark text-light py-4 mt-auto">
      <div className="container text-center">
        <h5 className="fw-bold">PropiedadChile - Inmobiliaria</h5>
        <p className="mb-0 text-muted">© 2026 Todos los derechos reservados. Equipo 13: Christopher, Benjamín y Eduardo.</p>
      </div>
    </footer>
  )
}
""",
    "pages/AgregarPropiedad.jsx": """// Creado por Christopher (CREATE)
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
""",
    "pages/EditarPropiedad.jsx": """// Creado por Eduardo (UPDATE)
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
""",
    "pages/EliminarPropiedad.jsx": """// Creado por Eduardo (DELETE)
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
""",
    "pages/VerPropiedades.jsx": """// Creado por Benjamín (READ)
import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { getPropiedades } from '../services/inmobiliariaApi'
import PropiedadCard from '../components/PropiedadCard'

export default function VerPropiedades() {
  const [propiedades, setPropiedades] = useState([])
  const [error, setError] = useState(null)
  const [filtro, setFiltro] = useState('')
  const [tipoFiltro, setTipoFiltro] = useState('')

  useEffect(() => {
    getPropiedades()
      .then(setPropiedades)
      .catch(err => setError(err.message))
  }, [])

  const propiedadesFiltradas = propiedades.filter(p => {
    const matchBusqueda = (p.titulo || '').toLowerCase().includes(filtro.toLowerCase()) || 
                          (p.ubicacion || '').toLowerCase().includes(filtro.toLowerCase())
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

        {/* Filtros */}
        <div className="row justify-content-center mb-5">
          <div className="col-md-8">
            <div className="card shadow-sm border-0 rounded-pill p-2">
              <div className="d-flex flex-column flex-md-row gap-2">
                <input 
                  type="text" 
                  className="form-control border-0 bg-light rounded-pill px-4 py-2" 
                  placeholder="Buscar por título o ciudad..." 
                  value={filtro}
                  onChange={e => setFiltro(e.target.value)}
                />
                <select 
                  className="form-select border-0 bg-light rounded-pill px-4 py-2" 
                  style={{maxWidth: '200px'}}
                  value={tipoFiltro}
                  onChange={e => setTipoFiltro(e.target.value)}
                >
                  <option value="">Cualquier tipo</option>
                  <option value="Casa">Casa</option>
                  <option value="Departamento">Departamento</option>
                  <option value="Terreno">Terreno</option>
                </select>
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
""",
    "components/PropiedadCard.jsx": """import { Link } from 'react-router-dom'
import { MapPin, BedDouble, Bath, Square } from 'lucide-react'

export default function PropiedadCard({ propiedad }) {
  // Datos por defecto por si la API no los trae
  const imagen = propiedad.imagen || 'https://images.unsplash.com/photo-1564013799919-ab600027ffc6?auto=format&fit=crop&q=80&w=800'
  const precio = propiedad.precio || 0
  
  return (
    <div className="card h-100 shadow-sm border-0 rounded-4 overflow-hidden prop-card-hover">
      <div className="position-relative">
        <img src={imagen} className="card-img-top" alt={propiedad.titulo} style={{height: '220px', objectFit: 'cover'}} />
        <span className="badge bg-primary position-absolute top-0 end-0 m-3 fs-6 rounded-pill">
          ${Number(precio).toLocaleString('es-CL')}
        </span>
        <span className="badge bg-dark position-absolute top-0 start-0 m-3 rounded-pill opacity-75">
          {propiedad.tipo || 'Propiedad'}
        </span>
      </div>
      
      <div className="card-body p-4">
        <h5 className="card-title fw-bold text-truncate mb-1">{propiedad.titulo}</h5>
        <p className="text-muted small mb-3 d-flex align-items-center">
          <MapPin size={16} className="me-1" /> {propiedad.ubicacion || 'Sin ubicación'}
        </p>
        
        <div className="d-flex justify-content-between text-muted small mb-4 pb-3 border-bottom">
          <span className="d-flex align-items-center" title="Habitaciones"><BedDouble size={18} className="me-1"/> {propiedad.habitaciones || 2}</span>
          <span className="d-flex align-items-center" title="Baños"><Bath size={18} className="me-1"/> {propiedad.banos || 1}</span>
          <span className="d-flex align-items-center" title="Metros Cuadrados"><Square size={18} className="me-1"/> {propiedad.metros || 60}m²</span>
        </div>
        
        <div className="d-flex gap-2">
          <button className="btn btn-outline-primary rounded-pill flex-grow-1 fw-bold" data-bs-toggle="modal" data-bs-target={`#modalGaleria-${propiedad.id}`}>
            Ver Galería
          </button>
          <Link to={`/editar/${propiedad.id}`} className="btn btn-light border rounded-circle p-2" title="Editar">✏️</Link>
          <Link to={`/eliminar/${propiedad.id}`} className="btn btn-light border rounded-circle p-2 text-danger" title="Eliminar">🗑️</Link>
        </div>
      </div>

      {/* Modal de Galería de Fotos (Requisito) */}
      <div className="modal fade" id={`modalGaleria-${propiedad.id}`} tabIndex="-1" aria-hidden="true">
        <div className="modal-dialog modal-lg modal-dialog-centered">
          <div className="modal-content rounded-4 border-0 shadow-lg">
            <div className="modal-header border-0 pb-0">
              <h5 className="modal-title fw-bold">{propiedad.titulo}</h5>
              <button type="button" className="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
            </div>
            <div className="modal-body p-0 mt-3 position-relative">
              <img src={imagen} className="img-fluid w-100" alt={propiedad.titulo} style={{maxHeight: '500px', objectFit: 'cover'}}/>
              
              <div className="p-4 bg-light">
                <h6 className="fw-bold mb-3">Opciones de Financiamiento</h6>
                {/* Acordeón de financiamiento (Requisito) */}
                <div className="accordion" id={`accordionFinanciamiento-${propiedad.id}`}>
                  <div className="accordion-item border-0 shadow-sm mb-2 rounded-3 overflow-hidden">
                    <h2 className="accordion-header">
                      <button className="accordion-button collapsed fw-bold bg-white" type="button" data-bs-toggle="collapse" data-bs-target={`#collapseOne-${propiedad.id}`}>
                        🏦 Crédito Hipotecario
                      </button>
                    </h2>
                    <div id={`collapseOne-${propiedad.id}`} className="accordion-collapse collapse" data-bs-parent={`#accordionFinanciamiento-${propiedad.id}`}>
                      <div className="accordion-body text-muted">
                        Simula tu crédito con pie del 20%. Tasas preferenciales desde 4.5% anual sujeto a evaluación comercial.
                      </div>
                    </div>
                  </div>
                  <div className="accordion-item border-0 shadow-sm rounded-3 overflow-hidden">
                    <h2 className="accordion-header">
                      <button className="accordion-button collapsed fw-bold bg-white" type="button" data-bs-toggle="collapse" data-bs-target={`#collapseTwo-${propiedad.id}`}>
                        🤝 Subsidio Habitacional
                      </button>
                    </h2>
                    <div id={`collapseTwo-${propiedad.id}`} className="accordion-collapse collapse" data-bs-parent={`#accordionFinanciamiento-${propiedad.id}`}>
                      <div className="accordion-body text-muted">
                        Aceptamos subsidios DS1 y DS19 dependiendo de la clasificación de la propiedad. Contacta a un asesor.
                      </div>
                    </div>
                  </div>
                </div>
                
                <hr className="my-4"/>
                
                <h6 className="fw-bold mb-3">Contacto con Asesor</h6>
                <form className="row g-2 needs-validation" onSubmit={(e) => { e.preventDefault(); alert('Mensaje enviado al asesor con éxito.') }}>
                  <div className="col-md-6">
                    <input type="text" className="form-control" placeholder="Tu Nombre" required />
                  </div>
                  <div className="col-md-6">
                    <input type="email" className="form-control" placeholder="Tu Email" required />
                  </div>
                  <div className="col-12">
                    <textarea className="form-control" rows="2" placeholder="Me interesa esta propiedad..." required></textarea>
                  </div>
                  <div className="col-12">
                    <button type="submit" className="btn btn-primary w-100 rounded-pill fw-bold">Enviar Mensaje</button>
                  </div>
                </form>
              </div>
            </div>
          </div>
        </div>
      </div>

    </div>
  )
}
""",
    "components/PropiedadForm.jsx": """import { useState, useEffect } from 'react'

export default function PropiedadForm({ onSubmit, valoresIniciales, textoBoton }) {
  const [datos, setDatos] = useState({
    titulo: '',
    ubicacion: '',
    precio: '',
    tipo: 'Casa',
    habitaciones: 2,
    banos: 1,
    metros: 50,
    imagen: ''
  })

  useEffect(() => {
    if (valoresIniciales) {
      setDatos(valoresIniciales)
    }
  }, [valoresIniciales])

  const handleChange = (e) => {
    const { name, value } = e.target
    setDatos(prev => ({ ...prev, [name]: value }))
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    // Validaciones básicas de formulario (Requisito)
    if(!datos.titulo || !datos.precio || !datos.ubicacion) {
        alert("Por favor completa los campos obligatorios.")
        return;
    }
    onSubmit(datos)
  }

  return (
    <form onSubmit={handleSubmit} className="row g-4">
      <div className="col-md-12">
        <label className="form-label fw-bold text-secondary">Título de la Propiedad *</label>
        <input 
          type="text" 
          name="titulo" 
          className="form-control form-control-lg bg-light border-0" 
          value={datos.titulo} 
          onChange={handleChange} 
          placeholder="Ej: Hermosa Casa en Ñuñoa"
          required 
        />
      </div>
      
      <div className="col-md-6">
        <label className="form-label fw-bold text-secondary">Tipo de Propiedad *</label>
        <select 
          name="tipo" 
          className="form-select form-select-lg bg-light border-0" 
          value={datos.tipo} 
          onChange={handleChange}
        >
          <option value="Casa">Casa</option>
          <option value="Departamento">Departamento</option>
          <option value="Terreno">Terreno</option>
          <option value="Oficina">Oficina</option>
        </select>
      </div>

      <div className="col-md-6">
        <label className="form-label fw-bold text-secondary">Precio (CLP) *</label>
        <div className="input-group input-group-lg">
          <span className="input-group-text bg-light border-0">$</span>
          <input 
            type="number" 
            name="precio" 
            className="form-control bg-light border-0" 
            value={datos.precio} 
            onChange={handleChange} 
            placeholder="150000000"
            required 
          />
        </div>
      </div>

      <div className="col-md-12">
        <label className="form-label fw-bold text-secondary">Ubicación *</label>
        <input 
          type="text" 
          name="ubicacion" 
          className="form-control form-control-lg bg-light border-0" 
          value={datos.ubicacion} 
          onChange={handleChange} 
          placeholder="Ej: Av. Irarrázaval 1234, Ñuñoa"
          required 
        />
      </div>

      <div className="col-md-4">
        <label className="form-label fw-bold text-secondary">Habitaciones</label>
        <input 
          type="number" 
          name="habitaciones" 
          className="form-control form-control-lg bg-light border-0" 
          value={datos.habitaciones} 
          onChange={handleChange} 
          min="0"
        />
      </div>

      <div className="col-md-4">
        <label className="form-label fw-bold text-secondary">Baños</label>
        <input 
          type="number" 
          name="banos" 
          className="form-control form-control-lg bg-light border-0" 
          value={datos.banos} 
          onChange={handleChange} 
          min="0"
        />
      </div>

      <div className="col-md-4">
        <label className="form-label fw-bold text-secondary">Metros Cuadrados (m²)</label>
        <input 
          type="number" 
          name="metros" 
          className="form-control form-control-lg bg-light border-0" 
          value={datos.metros} 
          onChange={handleChange} 
          min="0"
        />
      </div>

      <div className="col-md-12">
        <label className="form-label fw-bold text-secondary">URL de Imagen</label>
        <input 
          type="url" 
          name="imagen" 
          className="form-control form-control-lg bg-light border-0" 
          value={datos.imagen} 
          onChange={handleChange} 
          placeholder="https://ejemplo.com/foto.jpg"
        />
      </div>

      <div className="col-12 mt-5">
        <button type="submit" className="btn btn-primary btn-lg w-100 rounded-pill fw-bold shadow-sm">
          {textoBoton}
        </button>
      </div>
    </form>
  )
}
"""
}

for filepath, content in files.items():
    full_path = os.path.join(base_dir, filepath)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Files successfully generated.")
