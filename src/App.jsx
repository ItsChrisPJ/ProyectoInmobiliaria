import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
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
