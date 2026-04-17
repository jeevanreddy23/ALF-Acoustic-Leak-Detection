const state = {
    isScanning: false,
    confidence: 0,
    paths: {
        a: false,
        b: false,
        c: false
    },
    asset: {
        id: "SW-101",
        material: "Cast Iron",
        diameter: "150mm",
        location: "Badgerys Creek, NSW"
    }
};

const dom = {
    scanBtn: document.getElementById('scan-btn'),
    memoBtn: document.getElementById('memo-btn'),
    confidenceVal: document.getElementById('confidence-value'),
    indicatorA: document.getElementById('indicator-a'),
    indicatorB: document.getElementById('indicator-b'),
    indicatorC: document.getElementById('indicator-c'),
    systemStatus: document.getElementById('system-status'),
    modal: document.getElementById('memo-modal'),
    memoBody: document.getElementById('memo-body'),
    closeModal: document.getElementById('close-modal'),
    canvas: document.getElementById('fft-canvas')
};

const ctx = dom.canvas.getContext('2d');

function initFFT() {
    dom.canvas.width = dom.canvas.offsetWidth;
    dom.canvas.height = dom.canvas.offsetHeight;
}

function drawFFT(t) {
    if (!state.isScanning) {
        ctx.clearRect(0, 0, dom.canvas.width, dom.canvas.height);
        return;
    }
    
    ctx.clearRect(0, 0, dom.canvas.width, dom.canvas.height);
    ctx.beginPath();
    ctx.strokeStyle = '#00d2ff';
    ctx.lineWidth = 2;
    
    for (let i = 0; i < dom.canvas.width; i++) {
        const amplitude = Math.sin(i * 0.05 + t * 0.1) * 20 + Math.sin(i * 0.1 + t * 0.2) * 10;
        const y = dom.canvas.height / 2 + amplitude * (Math.random() * 0.5 + 0.5);
        if (i === 0) ctx.moveTo(i, y);
        else ctx.lineTo(i, y);
    }
    ctx.stroke();
    requestAnimationFrame((newT) => drawFFT(newT / 50));
}

function startFingerprint() {
    state.isScanning = true;
    state.confidence = 0;
    dom.scanBtn.textContent = "Analyzing Signal...";
    dom.scanBtn.disabled = true;
    dom.systemStatus.textContent = "Inference Active";
    dom.systemStatus.style.borderColor = "#00d2ff";
    dom.systemStatus.style.color = "#00d2ff";
    
    drawFFT(0);
    
    // Simulate Chain-of-Verification sequence
    setTimeout(() => {
        state.paths.a = true;
        dom.indicatorA.classList.add('success');
    }, 1000);
    
    setTimeout(() => {
        state.paths.b = true;
        dom.indicatorB.classList.add('success');
    }, 2000);
    
    setTimeout(() => {
        state.paths.c = true;
        dom.indicatorC.classList.add('success');
        completeInference();
    }, 3500);

    const interval = setInterval(() => {
        if (state.confidence < 95) {
            state.confidence += Math.random() * 5;
            dom.confidenceVal.textContent = `${Math.min(95.2, state.confidence).toFixed(1)}%`;
        } else {
            clearInterval(interval);
        }
    }, 200);
}

function completeInference() {
    state.isScanning = false;
    state.confidence = 95.2;
    dom.confidenceVal.textContent = "95.2%";
    dom.scanBtn.textContent = "Fingerprint Complete";
    dom.memoBtn.disabled = false;
    dom.systemStatus.textContent = "LEAK CONFIRMED";
    dom.systemStatus.style.borderColor = "#ff4d4d";
    dom.systemStatus.style.color = "#ff4d4d";
}

function generateMemo() {
    const today = new Date().toLocaleDateString();
    dom.memoBody.innerHTML = `
        <p><strong>Incident Ref:</strong> AC-2026-X99</p>
        <p><strong>Date:</strong> ${today}</p>
        <hr style="margin: 10px 0; opacity: 0.2;">
        <p><strong>Geotechnical Context:</strong> Western Sydney Aerotropolis (Bringelly Clay). Vp corrected for high damping.</p>
        <p><strong>Asset ID:</strong> ${state.asset.id} | ${state.asset.material} ${state.asset.diameter}</p>
        <p><strong>Location:</strong> ${state.asset.location} (Confirmed via Data.NSW GIS)</p>
        <p><strong>Acoustic Profile:</strong> Frequency peak at 640Hz. Signature matches 'Whistle/Hiss' LeakDB Profile.</p>
        <p><strong>Compliance:</strong> Standard NRW (Non-Revenue Water) 2026 Phase 1 Reporting.</p>
        <div style="margin-top: 20px; padding: 10px; background: rgba(0, 255, 136, 0.05); border-left: 4px solid var(--accent-green);">
            RECOMMENDATION: Immediate 'Find & Fix' dispatch. High correlation between acoustic signature and pressure drop.
        </div>
    `;
    dom.modal.classList.remove('hidden');
}

dom.scanBtn.addEventListener('click', startFingerprint);
dom.memoBtn.addEventListener('click', generateMemo);
dom.closeModal.addEventListener('click', () => dom.modal.classList.add('hidden'));

window.addEventListener('resize', initFFT);
initFFT();
