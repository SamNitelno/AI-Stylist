import { TryOnRequest, TryOnResponse, StatusMessage } from '../types/tryOn';

export const requestTryOn = async (
  payload: TryOnRequest,
  token: string
): Promise<TryOnResponse> => {
  const res = await fetch('/api/try-on/try-on', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(payload),
  });

  if (res.status === 401) {
    throw new Error('401 Unauthorized');
  }
  if (!res.ok) {
    const detail = await res.text().catch(() => `${res.status}`);
    throw new Error(`Try On request failed: ${detail}`);
  }

  return res.json();
};

export const connectStatusWS = (
  userId: string,
  token: string,
  targetId: string,
  onMessage: (msg: StatusMessage) => void,
  onClose?: () => void,
  onError?: (err: Event) => void
): WebSocket => {
  const ws = new WebSocket(
    `ws://localhost:8002/api/v1/ws/${userId}?token=${token}`
  );

  ws.onopen = () => {
    console.log('WS opened');
  };

  ws.onmessage = (event) => {
    const data: StatusMessage = JSON.parse(event.data);
    if (data.id && data.id !== targetId) return;
    onMessage(data);
  };

  ws.onclose = () => {
    console.log('WS closed');
    onClose?.();
  };

  ws.onerror = (error) => {
    console.error('WS error:', error);
    onError?.(error);
  };

  return ws;
};
