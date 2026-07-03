document.addEventListener('DOMContentLoaded', () => {
    loadHistory();

    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('file-input');

    // Drag and Drop Events
    dropzone.addEventListener('click', () => fileInput.click());
    dropzone.addEventListener('dragover', (e) => { e.preventDefault(); dropzone.classList.add('border-blue-500', 'bg-gray-900'); });
    dropzone.addEventListener('dragleave', () => { dropzone.classList.remove('border-blue-500', 'bg-gray-900'); });
    dropzone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropzone.classList.remove('border-blue-500', 'bg-gray-900');
        if(e.dataTransfer.files.length) handleUpload(e.dataTransfer.files[0]);
    });

    fileInput.addEventListener('change', (e) => {
        if(e.target.files.length) handleUpload(e.target.files[0]);
    });
});

async function handleUpload(file) {
    const formData = new FormData();
    formData.append('file', file);

    // UI State: Loading
    document.getElementById('dropzone').classList.add('hidden');
    document.getElementById('results-dashboard').classList.add('hidden');
    document.getElementById('master-score').classList.remove('flex');
    document.getElementById('master-score').classList.add('hidden');
    document.getElementById('loader').classList.remove('hidden');

    try {
        const response = await fetch('/api/analyze', { method: 'POST', body: formData });
        const data = await response.json();
        
        if(data.error) throw new Error(data.error);

        renderDashboard(data);
        loadHistory();
    } catch (error) {
        alert("Analysis failed: " + error.message);
        document.getElementById('dropzone').classList.remove('hidden');
    } finally {
        document.getElementById('loader').classList.add('hidden');
    }
}

function renderDashboard(data) {
    // 1. Overall Score
    document.getElementById('master-score').classList.remove('hidden');
    document.getElementById('master-score').classList.add('flex');
    document.getElementById('score-text').innerText = `${data.overall_score}/100`;

    // 2. Component Metrics
    const metricsContainer = document.getElementById('metrics-container');
    metricsContainer.innerHTML = '';
    for (const [key, value] of Object.entries(data.metrics)) {
        const label = key.charAt(0).toUpperCase() + key.slice(1);
        metricsContainer.innerHTML += `
            <div>
                <div class="flex justify-between text-sm font-medium text-gray-300">
                    <span>${label}</span>
                    <span>${value}%</span>
                </div>
                <div class="metric-bar-bg"><div class="metric-bar-fill" style="width: ${value}%"></div></div>
            </div>
        `;
    }

    // 3. Color Palette
    const paletteContainer = document.getElementById('palette-container');
    paletteContainer.innerHTML = data.color_palette.map(hex => `
        <div class="group relative cursor-pointer">
            <div class="w-10 h-10 rounded-full border border-white/20 shadow-lg" style="background-color: ${hex}"></div>
            <span class="absolute -bottom-6 left-1/2 -translate-x-1/2 text-[10px] bg-black px-2 py-1 rounded opacity-0 group-hover:opacity-100 transition">${hex}</span>
        </div>
    `).join('');

    // 4. Action Items (Fixes)
    const fixesList = document.getElementById('fixes-list');
    fixesList.innerHTML = data.action_items.map(item => `
        <li class="flex items-start gap-3 bg-white/5 p-4 rounded-xl border border-white/5">
            <div class="w-6 h-6 rounded-full bg-blue-500/20 text-blue-400 flex items-center justify-center shrink-0 mt-0.5">✓</div>
            <span>${item}</span>
        </li>
    `).join('');

    // 5. Accessibility Warnings
    const a11yList = document.getElementById('a11y-list');
    if (data.accessibility_warnings.length > 0) {
        a11yList.innerHTML = data.accessibility_warnings.map(warning => `
            <li class="flex items-start gap-2"><span class="text-red-500 mt-1">●</span> ${warning}</li>
        `).join('');
    } else {
        a11yList.innerHTML = '<li class="text-emerald-400 flex items-center gap-2">✓ No critical WCAG issues detected.</li>';
    }

    // Reveal Dashboard
    document.getElementById('results-dashboard').classList.remove('hidden');
}

async function loadHistory() {
    const response = await fetch('/api/history');
    const history = await response.json();
    const container = document.getElementById('history-container');
    
    container.innerHTML = history.map(item => `
        <div class="p-4 bg-white/5 rounded-xl border border-white/5 hover:border-white/20 hover:bg-white/10 transition cursor-pointer flex justify-between items-center">
            <div class="truncate max-w-[140px]">
                <p class="text-sm font-semibold text-gray-200 truncate">${item.filename}</p>
                <p class="text-[10px] text-gray-500">${item.date}</p>
            </div>
            <div class="w-8 h-8 rounded-full bg-blue-500/20 flex items-center justify-center text-xs font-bold text-blue-400">
                ${item.score}
            </div>
        </div>
    `).join('');
}