export interface TryOnItem {
  id: string; // UUID
  url: string;
  type: 'user' | 'system';
  body_part?: string;
}

export interface TryOnRequest {
  items: TryOnItem[];
  user_image_url: string;
}

export interface TryOnResponse {
  id: string;
}

export interface StatusMessage {
  id: string;
  status: 'pending' | 'processing' | 'completed';
  result_url?: string | null;
  url?: string | null;
}

export interface MediaUploadResponse {
  id: number;
  url: string;
  mime_type: string | null;
}
