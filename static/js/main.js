/**
 * AI Based Food Detection - Interactive Frontend Scripts
 */

document.addEventListener('DOMContentLoaded', () => {
    initWelcomeFilters();
    initDropZone();
    initSampleSelector();
    initCameraCapture();
    initThresholdSlider();
});

/* ----------------------------------------------------
   1. Welcome Page Food Filters
   ---------------------------------------------------- */
function initWelcomeFilters() {
    const filterButtons = document.querySelectorAll('.filter-btn');
    const foodCards = document.querySelectorAll('.food-card');

    if (!filterButtons.length || !foodCards.length) return;

    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            filterButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            const filter = btn.getAttribute('data-filter');

            foodCards.forEach(card => {
                const category = card.getAttribute('data-category');
                if (filter === 'all' || category === filter) {
                    card.style.display = 'flex';
                    card.style.animation = 'fadeIn 0.3s ease';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    });
}

/* ----------------------------------------------------
   2. Drag-and-Drop Image Uploader
   ---------------------------------------------------- */
function initDropZone() {
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const previewContainer = document.getElementById('preview-container');
    const previewImage = document.getElementById('preview-image');
    const removeBtn = document.getElementById('remove-image-btn');
    const uploadPrompt = document.getElementById('upload-prompt');
    const submitBtn = document.getElementById('submit-btn');

    if (!dropZone || !fileInput) return;

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, (e) => {
            e.preventDefault();
            e.stopPropagation();
            dropZone.classList.add('drag-over');
        });
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, (e) => {
            e.preventDefault();
            e.stopPropagation();
            dropZone.classList.remove('drag-over');
        });
    });

    dropZone.addEventListener('drop', (e) => {
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            fileInput.files = files;
            displayPreview(files[0]);
        }
    });

    dropZone.addEventListener('click', (e) => {
        if (e.target !== removeBtn && !previewContainer.contains(e.target)) {
            fileInput.click();
        }
    });

    fileInput.addEventListener('change', () => {
        if (fileInput.files.length > 0) {
            displayPreview(fileInput.files[0]);
        }
    });

    if (removeBtn) {
        removeBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            fileInput.value = '';
            previewContainer.style.display = 'none';
            uploadPrompt.style.display = 'flex';
            if (submitBtn) submitBtn.disabled = true;
        });
    }

    function displayPreview(file) {
        if (!file.type.match('image.*')) {
            alert('Please select a valid image file (JPG, PNG, WEBP).');
            return;
        }

        const reader = new FileReader();
        reader.onload = (e) => {
            previewImage.src = e.target.result;
            previewContainer.style.display = 'block';
            uploadPrompt.style.display = 'none';
            if (submitBtn) submitBtn.disabled = false;
        };
        reader.readAsDataURL(file);
    }
}

/* ----------------------------------------------------
   3. One-Click Sample Image Selector
   ---------------------------------------------------- */
function initSampleSelector() {
    const sampleItems = document.querySelectorAll('.sample-food-item');
    const sampleInput = document.getElementById('selected-sample-input');
    const fileInput = document.getElementById('file-input');
    const previewContainer = document.getElementById('preview-container');
    const previewImage = document.getElementById('preview-image');
    const uploadPrompt = document.getElementById('upload-prompt');
    const submitBtn = document.getElementById('submit-btn');

    if (!sampleItems.length) return;

    sampleItems.forEach(item => {
        item.addEventListener('click', () => {
            sampleItems.forEach(i => i.classList.remove('selected'));
            item.classList.add('selected');

            const sampleFile = item.getAttribute('data-sample');
            const sampleImgSrc = item.querySelector('img').src;

            if (sampleInput) sampleInput.value = sampleFile;
            if (fileInput) fileInput.value = ''; // clear custom upload

            if (previewImage && previewContainer) {
                previewImage.src = sampleImgSrc;
                previewContainer.style.display = 'block';
                if (uploadPrompt) uploadPrompt.style.display = 'none';
                if (submitBtn) submitBtn.disabled = false;
            }

            // Smooth scroll to uploader
            const uploaderSection = document.getElementById('uploader-section');
            if (uploaderSection) {
                uploaderSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }
        });
    });
}

/* ----------------------------------------------------
   4. Camera Capture Integration
   ---------------------------------------------------- */
function initCameraCapture() {
    const startCamBtn = document.getElementById('start-camera-btn');
    const cameraModal = document.getElementById('camera-modal');
    const closeCamBtn = document.getElementById('close-camera-btn');
    const captureBtn = document.getElementById('capture-btn');
    const video = document.getElementById('camera-stream');
    const canvas = document.getElementById('camera-canvas');
    const fileInput = document.getElementById('file-input');
    const previewImage = document.getElementById('preview-image');
    const previewContainer = document.getElementById('preview-container');
    const uploadPrompt = document.getElementById('upload-prompt');
    const submitBtn = document.getElementById('submit-btn');

    if (!startCamBtn || !cameraModal || !video) return;

    let mediaStream = null;

    startCamBtn.addEventListener('click', async () => {
        try {
            mediaStream = await navigator.mediaDevices.getUserMedia({
                video: { facingMode: 'environment', width: { ideal: 1280 }, height: { ideal: 720 } }
            });
            video.srcObject = mediaStream;
            cameraModal.style.display = 'flex';
        } catch (err) {
            console.error('Camera access error:', err);
            alert('Could not access camera. Please ensure permissions are granted or upload a file.');
        }
    });

    function stopCamera() {
        if (mediaStream) {
            mediaStream.getTracks().forEach(track => track.stop());
            mediaStream = null;
        }
        cameraModal.style.display = 'none';
    }

    if (closeCamBtn) closeCamBtn.addEventListener('click', stopCamera);

    if (captureBtn) {
        captureBtn.addEventListener('click', () => {
            if (!video || !canvas) return;
            canvas.width = video.videoWidth || 640;
            canvas.height = video.videoHeight || 480;
            const ctx = canvas.getContext('2d');
            ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

            canvas.toBlob((blob) => {
                const file = new File([blob], `camera_capture_${Date.now()}.jpg`, { type: 'image/jpeg' });
                const container = new DataTransfer();
                container.items.add(file);
                fileInput.files = container.files;

                if (previewImage) previewImage.src = canvas.toDataURL('image/jpeg');
                if (previewContainer) previewContainer.style.display = 'block';
                if (uploadPrompt) uploadPrompt.style.display = 'none';
                if (submitBtn) submitBtn.disabled = false;

                stopCamera();
            }, 'image/jpeg', 0.92);
        });
    }
}

/* ----------------------------------------------------
   5. Confidence Threshold Slider
   ---------------------------------------------------- */
function initThresholdSlider() {
    const slider = document.getElementById('conf-threshold');
    const display = document.getElementById('conf-val');

    if (!slider || !display) return;

    slider.addEventListener('input', () => {
        display.textContent = `${slider.value}%`;
    });
}
