/**
 * Crop Disease Detection & Advisory System - Frontend JavaScript
 */

let selectedFile = null;
let confidenceChart = null;
let currentLanguage = "en";

document.addEventListener("DOMContentLoaded", () => {
    initAuth();
    initUploadEvents();
    initChart();
});

// Authentication System with Saved Credentials & Remember Me
function initAuth() {
    const savedToken = localStorage.getItem("crop_auth_token") || getCookie("crop_auth_token");
    const savedUser = JSON.parse(localStorage.getItem("crop_auth_user") || "null");
    
    if (savedToken && savedUser) {
        setLoggedInState(savedUser.full_name, savedUser.email);
    }
    
    // Auto fill saved login credentials if Remember Me was selected
    const savedCreds = JSON.parse(localStorage.getItem("crop_remembered_creds") || "null");
    if (savedCreds) {
        const emailInput = document.getElementById("loginEmail");
        const passInput = document.getElementById("loginPassword");
        const remCheck = document.getElementById("rememberMe");
        
        if (emailInput) emailInput.value = savedCreds.email || "";
        if (passInput) passInput.value = savedCreds.password || "";
        if (remCheck) remCheck.checked = true;
    }
}

function setLoggedInState(name, email) {
    const authBtns = document.getElementById("authNavBtns");
    const profileNav = document.getElementById("userProfileNav");
    const nameDisplay = document.getElementById("userNameDisplay");
    
    if (authBtns) authBtns.classList.add("hidden");
    if (profileNav) profileNav.classList.remove("hidden");
    if (nameDisplay) nameDisplay.textContent = name;
    
    loadScanHistory();
}

function logoutUser() {
    localStorage.removeItem("crop_auth_token");
    localStorage.removeItem("crop_auth_user");
    deleteCookie("crop_auth_token");
    
    const authBtns = document.getElementById("authNavBtns");
    const profileNav = document.getElementById("userProfileNav");
    const historySection = document.getElementById("historySection");
    
    if (authBtns) authBtns.classList.remove("hidden");
    if (profileNav) profileNav.classList.add("hidden");
    if (historySection) historySection.classList.add("hidden");
}

async function handleLogin(e) {
    if (e) e.preventDefault();
    const email = document.getElementById("loginEmail").value.trim();
    const password = document.getElementById("loginPassword").value.trim();
    const rememberMe = document.getElementById("rememberMe").checked;
    
    const errEl = document.getElementById("loginError");
    const succEl = document.getElementById("loginSuccess");
    errEl.classList.add("hidden");
    succEl.classList.add("hidden");

    if (!email || !password) {
        errEl.textContent = "Please enter both email and password.";
        errEl.classList.remove("hidden");
        return;
    }

    try {
        const res = await fetch("/api/auth/login", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email, password, remember_me: rememberMe })
        });
        const data = await res.json();
        
        if (data.success) {
            localStorage.setItem("crop_auth_token", data.token);
            localStorage.setItem("crop_auth_user", JSON.stringify({ full_name: data.full_name, email: data.email }));
            
            if (rememberMe) {
                setCookie("crop_auth_token", data.token, 30);
                localStorage.setItem("crop_remembered_creds", JSON.stringify({ email, password }));
            } else {
                localStorage.removeItem("crop_remembered_creds");
            }
            
            setLoggedInState(data.full_name, data.email);
            closeModal('loginModal');
        } else {
            errEl.textContent = data.message || "Invalid email or password";
            errEl.classList.remove("hidden");
        }
    } catch (err) {
        errEl.textContent = "Server connection error.";
        errEl.classList.remove("hidden");
    }
}

async function handleRegister(e) {
    if (e) e.preventDefault();
    const fullName = document.getElementById("regFullName").value.trim();
    const email = document.getElementById("regEmail").value.trim();
    const password = document.getElementById("regPassword").value.trim();
    
    const errEl = document.getElementById("regError");
    errEl.classList.add("hidden");

    if (!fullName || !email || !password) {
        errEl.textContent = "All fields are required.";
        errEl.classList.remove("hidden");
        return;
    }

    try {
        const res = await fetch("/api/auth/register", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ full_name: fullName, email, password })
        });
        const data = await res.json();
        
        if (data.success) {
            closeModal('registerModal');
            openModal('loginModal');
            document.getElementById("loginEmail").value = email;
            document.getElementById("loginPassword").value = password;
            const succEl = document.getElementById("loginSuccess");
            succEl.textContent = "Account created successfully! Click Sign In below.";
            succEl.classList.remove("hidden");
        } else {
            errEl.textContent = data.message || "Registration failed";
            errEl.classList.remove("hidden");
        }
    } catch (err) {
        errEl.textContent = "Server connection error.";
        errEl.classList.remove("hidden");
    }
}

// File Selection & Drag & Drop Handling
function browseLeafFile() {
    const fileInput = document.getElementById("leafFileInput");
    if (fileInput) fileInput.click();
}

function initUploadEvents() {
    const dropZone = document.getElementById("dropZone");
    const fileInput = document.getElementById("leafFileInput");

    if (fileInput) {
        fileInput.addEventListener("change", (e) => {
            if (e.target.files && e.target.files.length > 0) {
                handleFileSelect(e.target.files[0]);
            }
        });
    }

    if (dropZone) {
        ['dragenter', 'dragover'].forEach(eventName => {
            dropZone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropZone.classList.add("dragover");
            });
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropZone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropZone.classList.remove("dragover");
            });
        });

        dropZone.addEventListener("drop", (e) => {
            const files = e.dataTransfer.files;
            if (files && files.length > 0) {
                handleFileSelect(files[0]);
            }
        });
    }
}

function handleFileSelect(file) {
    if (!file || !file.type.startsWith("image/")) {
        alert("Please select a valid image file (JPG, PNG, WEBP).");
        return;
    }
    selectedFile = file;
    const reader = new FileReader();
    reader.onload = (e) => {
        document.getElementById("imagePreview").src = e.target.result;
        document.getElementById("uploadPrompt").classList.add("hidden");
        document.getElementById("previewContainer").classList.remove("hidden");
        document.getElementById("analyzeBtn").disabled = false;
    };
    reader.readAsDataURL(file);
}

function resetUpload() {
    selectedFile = null;
    const fileInput = document.getElementById("leafFileInput");
    if (fileInput) fileInput.value = "";
    
    document.getElementById("uploadPrompt").classList.remove("hidden");
    document.getElementById("previewContainer").classList.add("hidden");
    document.getElementById("analyzeBtn").disabled = true;
    document.getElementById("resultSection").classList.add("hidden");
    document.getElementById("emptyResultPrompt").classList.remove("hidden");
}

// Preset Sample Leaves
function testSampleLeaf(type) {
    const canvas = document.createElement("canvas");
    canvas.width = 224;
    canvas.height = 320;
    const ctx = canvas.getContext("2d");
    
    if (type === 'corn_rust') {
        ctx.fillStyle = "#388e3c";
        ctx.fillRect(0, 0, 224, 320);
        ctx.fillStyle = "#d84315";
        for (let i = 0; i < 15; i++) {
            ctx.beginPath();
            ctx.ellipse(60 + (i*10)%100, 30 + i*18, 6, 14, Math.PI / 4, 0, 2 * Math.PI);
            ctx.fill();
        }
    } else if (type === 'tomato_blight') {
        ctx.fillStyle = "#43a047";
        ctx.fillRect(0, 0, 224, 224);
        ctx.fillStyle = "#4e342e";
        ctx.beginPath();
        ctx.arc(112, 112, 45, 0, 2 * Math.PI);
        ctx.fill();
    } else {
        ctx.fillStyle = "#2e7d32";
        ctx.fillRect(0, 0, 224, 224);
        ctx.fillStyle = "#3e2723";
        ctx.fillRect(40, 50, 140, 100);
    }
    
    canvas.toBlob((blob) => {
        const file = new File([blob], `sample_${type}.jpg`, { type: "image/jpeg" });
        handleFileSelect(file);
    }, 'image/jpeg');
}

// Camera Capture Support
let webcamStream = null;
function openCameraModal() {
    const modal = document.getElementById("cameraModal");
    modal.classList.remove("hidden");
    const video = document.getElementById("webcamVideo");
    
    navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" } })
        .then(stream => {
            webcamStream = stream;
            video.srcObject = stream;
        })
        .catch(err => {
            alert("Could not access camera: " + err.message);
            closeCameraModal();
        });
}

function closeCameraModal() {
    if (webcamStream) {
        webcamStream.getTracks().forEach(track => track.stop());
        webcamStream = null;
    }
    document.getElementById("cameraModal").classList.add("hidden");
}

function capturePhoto() {
    const video = document.getElementById("webcamVideo");
    const canvas = document.createElement("canvas");
    canvas.width = video.videoWidth || 640;
    canvas.height = video.videoHeight || 480;
    canvas.getContext("2d").drawImage(video, 0, 0);
    
    canvas.toBlob(blob => {
        const file = new File([blob], "camera_capture.jpg", { type: "image/jpeg" });
        handleFileSelect(file);
        closeCameraModal();
    }, 'image/jpeg');
}

// Language switch handler
function onLanguageChange() {
    currentLanguage = document.getElementById("languageSelect").value;
    if (selectedFile && !document.getElementById("resultSection").classList.contains("hidden")) {
        analyzeLeafImage();
    }
}

// Disease Prediction API Handler
async function analyzeLeafImage() {
    if (!selectedFile) return;

    const analyzeBtn = document.getElementById("analyzeBtn");
    const btnText = document.getElementById("analyzeBtnText");
    const loader = document.getElementById("analyzeLoader");
    const lang = document.getElementById("languageSelect").value;
    currentLanguage = lang;

    analyzeBtn.disabled = true;
    btnText.textContent = "Analyzing Crop Leaf...";
    loader.classList.remove("hidden");

    const formData = new FormData();
    formData.append("file", selectedFile);
    formData.append("lang", lang);

    const token = localStorage.getItem("crop_auth_token");
    const headers = {};
    if (token) {
        headers["Authorization"] = `Bearer ${token}`;
    }

    try {
        const res = await fetch("/api/predict", {
            method: "POST",
            headers: headers,
            body: formData
        });
        const data = await res.json();

        if (data.success) {
            displayResults(data);
        } else {
            alert("Analysis error: " + (data.detail || "Could not process image"));
        }
    } catch (err) {
        alert("Server request failed. Please check network connection.");
    } finally {
        analyzeBtn.disabled = false;
        btnText.textContent = "Detect Disease & Get Advisory";
        loader.classList.add("hidden");
    }
}

// Display Disease Advisory & Charts
function displayResults(data) {
    document.getElementById("emptyResultPrompt").classList.add("hidden");
    const resultSection = document.getElementById("resultSection");
    resultSection.classList.remove("hidden");
    resultSection.scrollIntoView({ behavior: "smooth" });

    const adv = data.advisory;
    const pred = data.prediction;

    document.getElementById("resDiseaseName").textContent = adv.disease_name;
    document.getElementById("resCropName").textContent = `Crop: ${adv.crop} (${adv.scientific_name || ''})`;
    document.getElementById("resConfidence").textContent = `${pred.confidence}% Confidence`;
    
    // Severity Badge
    const sevBadge = document.getElementById("resSeverity");
    sevBadge.textContent = adv.severity || "Moderate";
    if ((adv.severity || '').toLowerCase().includes("healthy")) {
        sevBadge.className = "px-3 py-1 rounded-full text-xs font-bold badge-healthy";
    } else if ((adv.severity || '').toLowerCase().includes("critical")) {
        sevBadge.className = "px-3 py-1 rounded-full text-xs font-bold badge-danger";
    } else {
        sevBadge.className = "px-3 py-1 rounded-full text-xs font-bold badge-warning";
    }

    document.getElementById("resSymptoms").textContent = adv.symptoms;
    document.getElementById("resOrganic").textContent = adv.organic_treatment;
    document.getElementById("resChemical").textContent = adv.chemical_treatment;
    document.getElementById("resPrevention").textContent = adv.prevention;

    // Recommended Pesticides List
    const pList = document.getElementById("resPesticides");
    pList.innerHTML = "";
    (adv.recommended_pesticides || []).forEach(p => {
        const li = document.createElement("li");
        li.className = "text-sm text-gray-700 bg-emerald-50 px-3 py-1.5 rounded-lg border border-emerald-100 font-semibold";
        li.textContent = "✔ " + p;
        pList.appendChild(li);
    });

    // Update Chart
    updateChart(pred.top3);

    // Refresh scan history if logged in
    if (localStorage.getItem("crop_auth_token")) {
        loadScanHistory();
    }
}

// Export / Print Diagnostic Report
function printDiagnosticReport() {
    window.print();
}

// Chart.js Visualization
function initChart() {
    const canvas = document.getElementById("probabilityChart");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    confidenceChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Top 1', 'Top 2', 'Top 3'],
            datasets: [{
                label: 'Confidence Score (%)',
                data: [0, 0, 0],
                backgroundColor: ['#16a34a', '#84cc16', '#ca8a04'],
                borderRadius: 6
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: { beginAtZero: true, max: 100 }
            }
        }
    });
}

function updateChart(top3) {
    if (!confidenceChart || !top3) return;
    const labels = top3.map(t => t.class.replace(/___/g, " - ").replace(/_/g, " "));
    const scores = top3.map(t => t.confidence);

    confidenceChart.data.labels = labels;
    confidenceChart.data.datasets[0].data = scores;
    confidenceChart.update();
}

// Fetch Scan History for Logged-In User
async function loadScanHistory() {
    const token = localStorage.getItem("crop_auth_token");
    if (!token) return;

    try {
        const res = await fetch("/api/history", {
            headers: { "Authorization": `Bearer ${token}` }
        });
        const data = await res.json();
        
        if (data.history && data.history.length > 0) {
            const hSec = document.getElementById("historySection");
            if (hSec) hSec.classList.remove("hidden");
            
            const tbody = document.getElementById("historyTableBody");
            if (tbody) {
                tbody.innerHTML = "";
                data.history.forEach(item => {
                    const tr = document.createElement("tr");
                    tr.className = "border-b text-sm hover:bg-gray-50";
                    tr.innerHTML = `
                        <td class="px-4 py-3 font-medium text-gray-900">${item.crop_name}</td>
                        <td class="px-4 py-3 text-emerald-700 font-semibold">${item.disease_name}</td>
                        <td class="px-4 py-3"><span class="bg-emerald-100 text-emerald-800 px-2 py-0.5 rounded-full text-xs font-bold">${item.confidence}%</span></td>
                        <td class="px-4 py-3 text-gray-500">${new Date(item.created_at).toLocaleDateString()}</td>
                    `;
                    tbody.appendChild(tr);
                });
            }
        }
    } catch (e) {
        console.error("Failed to load scan history", e);
    }
}

// Modal Helpers & Cookie Utilities
function openModal(id) { 
    const m = document.getElementById(id);
    if (m) m.classList.remove("hidden");
}
function closeModal(id) { 
    const m = document.getElementById(id);
    if (m) m.classList.add("hidden");
}

function setCookie(cname, cvalue, exdays) {
    const d = new Date();
    d.setTime(d.getTime() + (exdays * 24 * 60 * 60 * 1000));
    let expires = "expires=" + d.toUTCString();
    document.cookie = cname + "=" + cvalue + ";" + expires + ";path=/";
}

function getCookie(cname) {
    let name = cname + "=";
    let decodedCookie = decodeURIComponent(document.cookie);
    let ca = decodedCookie.split(';');
    for(let i = 0; i < ca.length; i++) {
        let c = ca[i].trim();
        if (c.indexOf(name) == 0) return c.substring(name.length, c.length);
    }
    return "";
}

function deleteCookie(cname) {
    document.cookie = cname + '=; expires=Thu, 01 Jan 1970 00:00:01 GMT; path=/;';
}
