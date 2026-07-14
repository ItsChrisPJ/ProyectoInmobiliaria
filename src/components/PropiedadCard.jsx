import { Link } from 'react-router-dom'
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
          <button className="btn btn-outline-primary rounded-pill flex-grow-1 fw-bold" data-bs-toggle="modal" data-bs-target={`#modalGaleria-${(propiedad._id || propiedad.id)}`}>
            Ver Galería
          </button>
          <Link to={`/editar/${(propiedad._id || propiedad.id)}`} className="btn btn-light border rounded-circle p-2" title="Editar">✏️</Link>
          <Link to={`/eliminar/${(propiedad._id || propiedad.id)}`} className="btn btn-light border rounded-circle p-2 text-danger" title="Eliminar">🗑️</Link>
        </div>
      </div>

      {/* Modal de Galería de Fotos (Requisito) */}
      <div className="modal fade" id={`modalGaleria-${(propiedad._id || propiedad.id)}`} tabIndex="-1" aria-hidden="true">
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
                <div className="accordion" id={`accordionFinanciamiento-${(propiedad._id || propiedad.id)}`}>
                  <div className="accordion-item border-0 shadow-sm mb-2 rounded-3 overflow-hidden">
                    <h2 className="accordion-header">
                      <button className="accordion-button collapsed fw-bold bg-white" type="button" data-bs-toggle="collapse" data-bs-target={`#collapseOne-${(propiedad._id || propiedad.id)}`}>
                        🏦 Crédito Hipotecario
                      </button>
                    </h2>
                    <div id={`collapseOne-${(propiedad._id || propiedad.id)}`} className="accordion-collapse collapse" data-bs-parent={`#accordionFinanciamiento-${(propiedad._id || propiedad.id)}`}>
                      <div className="accordion-body text-muted">
                        Simula tu crédito con pie del 20%. Tasas preferenciales desde 4.5% anual sujeto a evaluación comercial.
                      </div>
                    </div>
                  </div>
                  <div className="accordion-item border-0 shadow-sm rounded-3 overflow-hidden">
                    <h2 className="accordion-header">
                      <button className="accordion-button collapsed fw-bold bg-white" type="button" data-bs-toggle="collapse" data-bs-target={`#collapseTwo-${(propiedad._id || propiedad.id)}`}>
                        🤝 Subsidio Habitacional
                      </button>
                    </h2>
                    <div id={`collapseTwo-${(propiedad._id || propiedad.id)}`} className="accordion-collapse collapse" data-bs-parent={`#accordionFinanciamiento-${(propiedad._id || propiedad.id)}`}>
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
