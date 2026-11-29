let images = [];
let index = 0;

function get(id) {
    return document.getElementById(id);
}

function show() {
    if (images.length === 0) {
        get('original').removeAttribute('src');
        get('result').removeAttribute('src');
        get('counter').textContent = '0 / 0';
        return;
    }
    get('original').src = `/api/images/${encodeURIComponent(images[index].name)}`;
    get('result').removeAttribute('src');
    get('counter').textContent = `${index + 1} / ${images.length}`;
}

function prevImage() {
    if (index > 0) {
        index--;
        show();
    }
}

function nextImage() {
    if (index < images.length - 1) {
        index++;
        show();
    }
}

function processImage() {
    if (images.length > 0) {
        get('result').src = `/api/process/${encodeURIComponent(images[index].name)}`;
    }
}

async function uploadImage() {
    const file = get('file').files[0];
    if (!file) {
        return;
    }
    const data = new FormData();
    data.append('img', file);
    const response = await fetch('/api/images', {
        method: 'POST',
        body: data
    });
    if (!response.ok) {
        alert('Ошибка загрузки изображения');
        return;
    }
    images = await response.json();
    index = images.findIndex(function(img) {
        return img.name === file.name;
    });
    if (index < 0) {
        index = 0;
    }
    show();
}

async function loadImages() {
    const response = await fetch('/api/images');
    images = await response.json();
    index = 0;
    show();
}

get('prev').onclick = prevImage;
get('next').onclick = nextImage;
get('process').onclick = processImage;
get('upload').onclick = uploadImage;

loadImages();
