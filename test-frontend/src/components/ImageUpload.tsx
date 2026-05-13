import React, { useState, useRef } from 'react';
import { uploadImage } from '../api/media';
import styles from './ImageUpload.module.css';

interface ImageUploadProps {
  label: string;
  onUpload: (url: string, id: number) => void;
  entityType: string;
  entityId: number;
  token: string;
  onUnauthorized: () => void;
}

const ImageUpload: React.FC<ImageUploadProps> = ({
  label,
  onUpload,
  entityType,
  entityId,
  token,
  onUnauthorized,
}) => {
  const [mode, setMode] = useState<'file' | 'url'>('file');
  const [urlInput, setUrlInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    setLoading(true);
    setError(null);

    try {
      const result = await uploadImage(file, entityType, entityId, token);
      onUpload(result.url, result.id);
      setPreview(URL.createObjectURL(file));
    } catch (err: any) {
      if (err.message === '401 Unauthorized') {
        onUnauthorized();
        return;
      }
      setError(err.message || 'Ошибка загрузки');
    } finally {
      setLoading(false);
    }
  };

  const handleUrlSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!urlInput.trim()) return;
    setError(null);
    setPreview(urlInput.trim());
    onUpload(urlInput.trim(), Date.now());
    setUrlInput('');
  };

  return (
    <div className={styles.wrapper}>
      <div className={styles.label}>{label}</div>

      <div className={styles.tabs}>
        <button
          className={`${styles.tab} ${mode === 'file' ? styles.tabActive : ''}`}
          onClick={() => { setMode('file'); setError(null); }}
          type="button"
        >
          ФАЙЛ
        </button>
        <button
          className={`${styles.tab} ${mode === 'url' ? styles.tabActive : ''}`}
          onClick={() => { setMode('url'); setError(null); }}
          type="button"
        >
          ССЫЛКА
        </button>
      </div>

      {mode === 'file' ? (
        <div className={styles.controls}>
          <input
            ref={inputRef}
            type="file"
            accept="image/*"
            style={{ display: 'none' }}
            onChange={handleFileChange}
          />
          <button onClick={() => inputRef.current?.click()} disabled={loading}>
            {loading ? 'ЗАГРУЗКА...' : 'ВЫБРАТЬ ФАЙЛ'}
          </button>
        </div>
      ) : (
        <form onSubmit={handleUrlSubmit} className={styles.urlForm}>
          <input
            type="url"
            value={urlInput}
            onChange={(e) => setUrlInput(e.target.value)}
            placeholder="https://..."
            className={styles.urlInput}
            required
          />
          <button type="submit">ДОБАВИТЬ</button>
        </form>
      )}

      {error && <div className={styles.error}>{error}</div>}
      {preview && (
        <div className={styles.preview}>
          <img src={preview} alt="preview" className={styles.img} onError={() => { setPreview(null); setError('Не удалось загрузить изображение'); }} />
        </div>
      )}
    </div>
  );
};

export default ImageUpload;
