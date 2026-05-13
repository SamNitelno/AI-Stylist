import { MediaUploadResponse } from '../types/tryOn';

export const uploadImage = async (
  file: File,
  entityType: string,
  entityId: number,
  token: string
): Promise<MediaUploadResponse> => {
  const formData = new FormData();
  formData.append('file', file);

  const res = await fetch(
    `/api/media/media/${entityType}/${entityId}?is_primary=false`,
    {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${token}`,
      },
      body: formData,
    }
  );

  if (res.status === 401) {
    throw new Error('401 Unauthorized');
  }
  if (!res.ok) {
    throw new Error(`Media upload failed: ${res.status}`);
  }

  return res.json();
};
