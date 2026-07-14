export default function Buscador({ valor, onChange, placeholder }) {
  return (
    <div className="mb-4">
      <input
        type="text"
        className="form-control"
        placeholder={placeholder || 'Buscar por ID o cliente...'}
        value={valor}
        onChange={(e) => onChange(e.target.value)}
      />
    </div>
  )
}