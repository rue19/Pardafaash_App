const fileInput = document.getElementById('fileInput');
const linkInput = document.getElementById('linkInput');
const analyzeBtn = document.getElementById('analyzeBtn');
const resetBtn = document.getElementById('resetBtn');
const feedback = document.getElementById('feedback');
const feedbackMessage = document.getElementById('feedbackMessage');
const reportBtn = document.getElementById('reportBtn');

let lastAnalyzedContentId = null;

function setProcessing() {
  feedback.className = 'feedback';
  feedbackMessage.textContent = 'Analyzing...';
  reportBtn.classList.add('hidden');
  feedback.classList.remove('fake', 'clean', 'hidden');
}

function setResult(isFake, confidence) {
  feedback.className = 'feedback';
  feedbackMessage.textContent = isFake
    ? `Deepfake Detected! Confidence: ${confidence * 100}%`
    : `No Deepfake Detected. Confidence: ${confidence * 100}%`;

  feedback.classList.add(isFake ? 'fake' : 'clean');
  reportBtn.classList.toggle('hidden', !isFake);
}

function setError(message) {
  feedback.className = 'feedback fake';
  feedbackMessage.textContent = message;
  reportBtn.classList.add('hidden');
}

analyzeBtn.addEventListener('click', async () => {
  const file = fileInput.files[0];
  const url = linkInput.value.trim();

  if (!file && !url) return setError('Please upload a file or paste a URL.');

  setProcessing();

  try {
    const formData = new FormData();
    if (file) formData.append('file', file);
    if (url) formData.append('url', url);

    const response = await fetch('http://127.0.0.1:8000/analyze', {
      method: 'POST',
      body: formData,
    });

    const data = await response.json();
    lastAnalyzedContentId = data.content_id;
    setResult(data.deepfake, data.confidence);
  } catch (err) {
    setError('Failed to analyze. Try again.');
    console.error(err);
  }
});

resetBtn.addEventListener('click', () => {
  fileInput.value = '';
  linkInput.value = '';
  feedback.classList.add('hidden');
  reportBtn.classList.add('hidden');
  lastAnalyzedContentId = null;
});

reportBtn.addEventListener('click', async () => {
  if (!lastAnalyzedContentId) return;

  try {
    await fetch('http://127.0.0.1:8000/report', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        content_id: lastAnalyzedContentId,
        reason: 'Deepfake detected',
        region: 'India',
      }),
    });
    alert('Report sent!');
  } catch (err) {
    alert('Failed to send report.');
    console.error(err);
  }
});
