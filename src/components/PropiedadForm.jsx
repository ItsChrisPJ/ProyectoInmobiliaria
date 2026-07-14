import { useState, useEffect } from 'react'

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
