const img1 = document.getElementById("img1");
const img2 = document.getElementById("img2");
const urlInputFirst = document.getElementById("url1");
const urlInputSecond = document.getElementById("url2");
const promptTextarea = document.getElementById("prompt");
const form = document.getElementById('form');
let default_url = 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTl20Tuf0ZhpbNa24X1Kaw3NgZ1Rhy2bdbkGw&s'

urlInputFirst.addEventListener('input', (event) => {
    if (event.target.value == '') {
        img1.src = default_url;
    } else {
        img1.src = event.target.value;
    }
});

urlInputSecond.addEventListener('input', (event) => {
    if (event.target.value == '') {
        img2.src = default_url;
    } else {
        img2.src = event.target.value;
    }
});

form.addEventListener('submit', async (event) => {
    event.preventDefault();
    
    const jsonData = {
        "prompt": promptTextarea.value,
        "image_urls": [urlInputFirst.value, urlInputSecond.value],
        "model": "google/gemini-2.5-flash-image",
        "aspect_ratio": "3:4",
        "quality": "medium"
    };
    
    console.log('Отправляемые данные:', jsonData); 
    
    try {
        const response = await fetch('http://localhost:8004/api/v1/polza/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(jsonData)
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const result = await response.json();
        console.log('Ответ:', result);
        
    } catch (error) {
        console.error('Ошибка:', error);
        alert('Произошла ошибка при отправке запроса');
    }
});