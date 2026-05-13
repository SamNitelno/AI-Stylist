import React, { useState, useRef, useCallback, useEffect, useMemo } from 'react';
import { requestTryOn, connectStatusWS } from './api/tryOn';
import { TryOnItem, StatusMessage } from './types/tryOn';
import { decodeJwt } from './utils/jwt';
import { generateUUID } from './utils/uuid';
import ImageUpload from './components/ImageUpload';
import Spinner from './components/Spinner';
import styles from './App.module.css';

const STORAGE_KEY = 'ai_stylist_token';

const App: React.FC = () => {
  const [token, setToken] = useState<string | null>(() => {
    return localStorage.getItem(STORAGE_KEY);
  });

  const [tokenInput, setTokenInput] = useState('');

  const userId = useMemo(() => {
    if (!token) return null;
    const payload = decodeJwt(token);
    return payload?.sub as string | undefined | null;
  }, [token]);

  const [userImageUrl, setUserImageUrl] = useState<string | null>(null);
  const [items, setItems] = useState<(TryOnItem & { previewId: number })[]>([]);
  const [generationId, setGenerationId] = useState<string | null>(null);
  const [status, setStatus] = useState<string | null>(null);
  const [resultUrl, setResultUrl] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const wsRef = useRef<WebSocket | null>(null);
  const hasCompletedRef = useRef(false);

  const handleLogin = (e: React.FormEvent) => {
    e.preventDefault();
    if (!tokenInput.trim()) return;
    localStorage.setItem(STORAGE_KEY, tokenInput.trim());
    setToken(tokenInput.trim());
    setTokenInput('');
  };

  const handleLogout = () => {
    localStorage.removeItem(STORAGE_KEY);
    setToken(null);
    setUserImageUrl(null);
    setItems([]);
    setGenerationId(null);
    setStatus(null);
    setResultUrl(null);
    setError(null);
    wsRef.current?.close();
    wsRef.current = null;
    hasCompletedRef.current = false;
  };

  const handleUnauthorized = () => {
    localStorage.removeItem(STORAGE_KEY);
    setToken(null);
    setError('СЕССИЯ ИСТЕКЛА. АВТОРИЗУЙТЕСЬ ЗАНОВО.');
    wsRef.current?.close();
    wsRef.current = null;
    setGenerationId(null);
    setStatus(null);
  };

  const handleUserImageUpload = (url: string, _id: number) => {
    setUserImageUrl(url);
    setError(null);
  };

  const handleItemUpload = (url: string, _id: number) => {
    const newItem: TryOnItem & { previewId: number } = {
      id: generateUUID(),
      url,
      type: 'user',
      previewId: Date.now(),
    };
    setItems((prev) => [...prev, newItem]);
    setError(null);
  };

  const removeItem = (previewId: number) => {
    setItems((prev) => prev.filter((item) => item.previewId !== previewId));
  };

  const clearGenerationState = () => {
    setGenerationId(null);
    setStatus(null);
    hasCompletedRef.current = false;
  };

  const handleTryOn = async () => {
    if (!userImageUrl || items.length === 0 || !token || !userId) return;

    setError(null);
    setResultUrl(null);
    clearGenerationState();
    wsRef.current?.close();

    try {
      const response = await requestTryOn(
        {
          items: items.map((i) => ({
            id: i.id,
            url: i.url,
            type: i.type,
          })),
          user_image_url: userImageUrl,
        },
        token
      );

      setGenerationId(response.id);
      setStatus('ОЖИДАНИЕ');
      hasCompletedRef.current = false;

      wsRef.current = connectStatusWS(
        userId,
        token,
        response.id,
        (msg: StatusMessage) => {
          setStatus(msg.status.toUpperCase());

          if (msg.status === 'completed') {
            setResultUrl(msg.result_url || msg.url || null);
            hasCompletedRef.current = true;
            wsRef.current?.close();
          }
        },
        () => {
          if (!hasCompletedRef.current) {
            setError('СОЕДИНЕНИЕ ЗАКРЫТО. НАЖМИТЕ ПРИМЕРИТЬ ЕЩЁ РАЗ.');
            clearGenerationState();
          }
        },
        (_err: Event) => {
          setError('ОШИБКА WEBSOCKET. НАЖМИТЕ ПРИМЕРИТЬ ЕЩЁ РАЗ.');
          clearGenerationState();
        }
      );
    } catch (err: any) {
      if (err.message === '401 Unauthorized') {
        handleUnauthorized();
        return;
      }
      setError((err.message || 'ОШИБКА ЗАПРОСА').toUpperCase());
    }
  };

  const resetResult = useCallback(() => {
    setResultUrl(null);
    setGenerationId(null);
    setStatus(null);
    setError(null);
    hasCompletedRef.current = false;
  }, []);

  useEffect(() => {
    return () => {
      wsRef.current?.close();
    };
  }, []);

  return (
    <div className={styles.container}>
      <main className={styles.main}>
        <section className={styles.authSection}>
          {token ? (
            <div className={styles.authInfo}>
              <div className={styles.userInfo}>
                АВТОРИЗОВАН {userId ? `• ПОЛЬЗОВАТЕЛЬ: ${userId}` : ''}
              </div>
              <button onClick={handleLogout}>ВЫЙТИ</button>
            </div>
          ) : (
            <form onSubmit={handleLogin} className={styles.authForm}>
              <input
                type="text"
                value={tokenInput}
                onChange={(e) => setTokenInput(e.target.value)}
                placeholder="Введите Bearer токен..."
                className={styles.tokenInput}
              />
              <button type="submit">ВОЙТИ</button>
            </form>
          )}
        </section>

        {token && (
          <>
            <section className={styles.section}>
              <h2 className={styles.sectionTitle}>ВАШЕ ФОТО</h2>
              {!userImageUrl ? (
                <ImageUpload
                  label="ЗАГРУЗИТЕ ФОТО"
                  onUpload={handleUserImageUpload}
                  entityType="user_photo"
                  entityId={1}
                  token={token}
                  onUnauthorized={handleUnauthorized}
                />
              ) : (
                <div className={styles.uploaded}>
                  <div className={styles.ok}>{userImageUrl}</div>
                  <button onClick={() => { setUserImageUrl(null); }}>
                    УДАЛИТЬ
                  </button>
                </div>
              )}
            </section>

            <section className={styles.section}>
              <h2 className={styles.sectionTitle}>ВЕЩИ ({items.length})</h2>
              {items.map((item) => (
                <div key={item.previewId} className={styles.itemRow}>
                  <div className={styles.itemUrl}>{item.url}</div>
                  <button onClick={() => removeItem(item.previewId)}>УДАЛИТЬ</button>
                </div>
              ))}
              <ImageUpload
                label="ДОБАВИТЬ ВЕЩЬ"
                onUpload={handleItemUpload}
                entityType="item_image"
                entityId={items.length + 1}
                token={token}
                onUnauthorized={handleUnauthorized}
              />
            </section>

            {generationId && !resultUrl ? (
              <section className={styles.section}>
                <div className={styles.statusRow}>
                  <span className={styles.statusLabel}>СТАТУС:</span>
                  <span>{status}</span>
                </div>
                <div className={styles.spinnerWrap}>
                  <Spinner size={120} />
                </div>
                <div className={styles.generationId}>ID: {generationId}</div>
              </section>
            ) : (
              <div className={styles.actions}>
                <button
                  onClick={handleTryOn}
                  disabled={!userImageUrl || items.length === 0}
                  className={styles.tryOnBtn}
                >
                  ПРИМЕРИТЬ
                </button>
              </div>
            )}
          </>
        )}

        {error && <div className={styles.error}>{error}</div>}

        {resultUrl && (
          <section className={styles.result}>
            <div className={styles.resultLabel}>РЕЗУЛЬТАТ</div>
            <div className={styles.resultImageWrap}>
              <img src={resultUrl} alt="result" className={styles.resultImg} />
            </div>
            <button onClick={resetResult} className={styles.resetBtn}>
              НОВАЯ ПРИМЕРКА
            </button>
          </section>
        )}
      </main>
    </div>
  );
};

export default App;