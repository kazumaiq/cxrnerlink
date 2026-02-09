type UploadFormProps = {
  upc: string;
  onUpcChange: (value: string) => void;
  onSubmit: () => void;
  loading?: boolean;
};

export default function UploadForm({ upc, onUpcChange, onSubmit, loading }: UploadFormProps) {
  return (
    <div className="upload-form">
      <div className="form-row">
        <label>UPC код</label>
        <input
          type="text"
          value={upc}
          onChange={(event) => onUpcChange(event.target.value)}
          placeholder="Например: 123456789012"
          inputMode="numeric"
          pattern="\\d*"
        />
      </div>
      <div className="form-row">
        <label>Обложка (опционально)</label>
        <input type="file" accept="image/*" />
      </div>
      <button className="btn btn-primary" onClick={onSubmit} disabled={loading}>
        {loading ? "Генерирую..." : "Найти релиз"}
      </button>
    </div>
  );
}
