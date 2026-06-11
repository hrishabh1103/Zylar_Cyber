const API_URL = 'http://localhost:8000';
let previousLogsCount = 0;
let currentThreatData = [];
let attackChartInstance = null;

async function fetchThreats() {
    try {
        const response = await fetch(`${API_URL}/analysis`);
        const data = await response.json();
        renderThreats(data);
    } catch (error) {
        console.error('Error fetching threats:', error);
    }
}

function getRiskBadgeClass(score) {
    if (score >= 70) return 'risk-high';
    if (score >= 40) return 'risk-medium';
    return 'risk-low';
}

function formatDate(isoString) {
    const d = new Date(isoString);
    return `${d.toLocaleTimeString()} ${d.getMilliseconds()}ms`;
}

function renderThreats(threats) {
    const tbody = document.getElementById('logs-table').getElementsByTagName('tbody')[0] || document.getElementById('threat-body');
    const totalEl = document.getElementById('stats-total') || document.getElementById('total-events');
    const highRiskEl = document.getElementById('stats-threats') || document.getElementById('high-risk');
    const bruteForceEl = document.getElementById('stats-bruteforce') || document.getElementById('brute-force-count');
    const portScanEl = document.getElementById('stats-portscan') || document.getElementById('port-scan-count');
    const ransomwareEl = document.getElementById('stats-ransomware') || document.getElementById('ransomware-count');
    const c2El = document.getElementById('stats-c2') || document.getElementById('c2-count');
    
    // Check if new rows added to trigger animation
    const isNew = threats.length > previousLogsCount;
    
    if (totalEl) totalEl.textContent = threats.length;
    
    const highRiskCount = threats.filter(t => t.risk_score >= 70).length;
    if (highRiskEl) highRiskEl.textContent = highRiskCount;
    
    let bFC = 0, pSC = 0, rWC = 0, c2C = 0;
    threats.forEach(t => {
        let type = (t.attack_type || '').toLowerCase();
        if (type.includes('brute')) bFC++;
        else if (type.includes('port scan')) pSC++;
        else if (type.includes('ransomware')) rWC++;
        else if (type.includes('c2')) c2C++;
    });
    if (bruteForceEl) bruteForceEl.textContent = bFC;
    if (portScanEl) portScanEl.textContent = pSC;
    if (ransomwareEl) ransomwareEl.textContent = rWC;
    if (c2El) c2El.textContent = c2C;
    
    // Update state and chart
    currentThreatData = threats;
    updateChart(bFC, pSC, rWC, c2C);
    
    if (tbody) tbody.innerHTML = '';
    
    threats.forEach((threat, index) => {
        const tr = document.createElement('tr');
        if (isNew && index === 0) {
            tr.classList.add('row-enter-active');
        }
        
        tr.innerHTML = `
            <td style="color: var(--text-muted); font-size: 0.9em;">
                ${formatDate(threat.timestamp)}
            </td>
            <td style="font-family: monospace;">${threat.ip_address}</td>
            <td>${threat.username}</td>
            <td>
                ${threat.attack_type} 
                <span style="font-size: 0.7em; color: var(--text-muted)">(${threat.classification_source})</span>
            </td>
            <td>
                <span class="risk-badge ${getRiskBadgeClass(threat.risk_score)}">
                    ${threat.risk_score}
                </span>
            </td>
            <td>${threat.suggested_mitigation}</td>
        `;
        if (tbody) tbody.appendChild(tr);
    });
    
    previousLogsCount = threats.length;
}

let pollingInterval;

// Initialize the KAUTILYAM Engine with TTS Audio
function startKautilyamEngine() {
    // Hide overlay, show dashboard
    document.getElementById('init-modal-overlay').style.display = 'none';
    document.getElementById('main-dashboard').style.display = 'flex';

    // Text to Speech
    if ('speechSynthesis' in window) {
        const msg = new SpeechSynthesisUtterance("Hi. Welcome to Kautilyam, the most advanced cybersecurity threat hunting system. Here we go.");
        
        // Wait for voices to load if needed
        let voices = window.speechSynthesis.getVoices();
        if (voices.length === 0) {
            window.speechSynthesis.onvoiceschanged = () => {
                voices = window.speechSynthesis.getVoices();
                msg.voice = voices.find(v => v.name.includes('Google') || v.name.includes('Samantha') || v.name.includes('Zira')) || null;
                msg.pitch = 1.0;
                msg.rate = 0.9;
                window.speechSynthesis.speak(msg);
            };
        } else {
            msg.voice = voices.find(v => v.name.includes('Google') || v.name.includes('Samantha') || v.name.includes('Zira')) || null;
            msg.pitch = 1.0;
            msg.rate = 0.9;
            window.speechSynthesis.speak(msg);
        }
    }

    // Begin Auto-fetching logs
    fetchThreats();
    if (!pollingInterval) {
        pollingInterval = setInterval(fetchThreats, 2000);
    }
}

// Control Panel Logic
const simInput = document.getElementById('simulation-command');
const simOutput = document.getElementById('simulation-output');
const simBtn = document.getElementById('btn-run-sim');

function appendToLog(text, className = '') {
    if (!simOutput) return;
    const div = document.createElement('div');
    div.textContent = text;
    div.className = 'log-entry ' + className;
    simOutput.appendChild(div);
    simOutput.scrollTop = simOutput.scrollHeight;
}

async function runSimulation() {
    if (!simInput || !simInput.value) return;
    const command = simInput.value.trim();
    if (!command) return;
    
    simInput.value = '';
    appendToLog(`> Executing: ${command}`, 'text-muted');
    
    if (command === 'help') {
        appendToLog('Supported payloads:', '');
        appendToLog('  ssh-brute <ip> <user>    Simulate SSH brute force attack', '');
        appendToLog('  portscan <ip>            Simulate network port scan', '');
        appendToLog('  ransomware <ip> <file>   Simulate ransomware file encryption', '');
        appendToLog('  c2-connect <ip>          Simulate C2 beaconing', '');
        appendToLog('  clear                    Clear logs', '');
        return;
    }
    
    if (command === 'clear') {
        simOutput.innerHTML = '';
        return;
    }
    
    const parts = command.split(' ');
    const cmd = parts[0];
    let payload = null;
    
    if (cmd === 'ssh-brute') {
        payload = { type: 'brute_force', target_ip: parts[1] || '10.0.0.5', username: parts[2] || 'root' };
    } else if (cmd === 'portscan') {
        payload = { type: 'port_scan', target_ip: parts[1] || '10.0.0.5' };
    } else if (cmd === 'ransomware') {
        payload = { type: 'ransomware', target_ip: parts[1] || '10.0.0.5', file: parts[2] || 'documents.zip' };
    } else if (cmd === 'c2-connect') {
        payload = { type: 'c2', target_ip: parts[1] || '10.0.0.5' };
    } else {
        appendToLog(`Command not found: ${cmd}. Type 'help' for options.`, '');
        return;
    }
            
    try {
        appendToLog('Pending API simulation request...', 'text-muted');
        const response = await fetch(`${API_URL}/api/simulate-attack`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const data = await response.json();
        if (response.ok) {
            appendToLog(`[SUCCESS] ${data.message || 'Attack simulated.'}`, 'text-success');
            setTimeout(fetchThreats, 200); // Trigger a quick refresh
        } else {
            appendToLog(`[ERROR] ${data.detail || 'Failed to simulate'}`, 'text-danger');
        }
    } catch (err) {
        appendToLog(`[ERROR] Network error: ${err.message}`, 'text-danger');
    }
}

if (simBtn) {
    simBtn.addEventListener('click', runSimulation);
}
if (simInput) {
    simInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') runSimulation();
    });
}

// Simple Layout Tab Switching logic
function switchTab(tabId, element) {
    const tabs = document.querySelectorAll('.tab-view');
    tabs.forEach(tab => tab.style.display = 'none');
    
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => item.classList.remove('active'));
    
    const activeView = document.getElementById('view-' + tabId);
    if (activeView) activeView.style.display = 'block';
    
    if (element) {
        element.classList.add('active');
    }
    
    // We removed the page title change since the new layout has a permanent overview banner,
    // but we can still keep it if needed.
}

// Sliding Drawer Logic
function toggleDrawer() {
    const drawer = document.getElementById('simulation-drawer');
    const overlay = document.getElementById('drawer-overlay');
    if (drawer && overlay) {
        drawer.classList.toggle('open');
        overlay.classList.toggle('open');
    }
}

// Chart Logic
function updateChart(brute, portscan, ransomware, c2) {
    const ctx = document.getElementById('attackTypeChart');
    if (!ctx) return;
    
    if (attackChartInstance) {
        attackChartInstance.data.datasets[0].data = [brute, portscan, ransomware, c2];
        attackChartInstance.update();
        return;
    }
    
    if (typeof Chart !== 'undefined') {
        attackChartInstance = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Brute Force', 'Port Scan', 'Ransomware', 'C2 Beacon'],
                datasets: [{
                    data: [brute, portscan, ransomware, c2],
                    backgroundColor: [
                        '#10B981', // Green
                        '#F59E0B', // Yellow
                        '#8B5CF6', // Purple
                        '#F97316'  // Orange
                    ],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { position: 'bottom' }
                }
            }
        });
    }
}

// Export Logic
function downloadReport() {
    if (!currentThreatData || currentThreatData.length === 0) {
        alert("No telemetry data available to export.");
        return;
    }

    let csvContent = "data:text/csv;charset=utf-8,";
    csvContent += "Timestamp,Source IP,Username,Attack Type,Risk Score,Suggested Mitigation\n";

    currentThreatData.forEach(t => {
        let row = [
            t.timestamp || "N/A",
            t.ip_address || "N/A",
            t.username || "N/A",
            t.attack_type || "N/A",
            t.risk_score || 0,
            `"${(t.suggested_mitigation || '').replace(/"/g, '""')}"`
        ];
        csvContent += row.join(",") + "\n";
    });

    const encodedUri = encodeURI(csvContent);
    const link = document.createElement("a");
    link.setAttribute("href", encodedUri);
    link.setAttribute("download", `zylar-lite-threat-report-${Date.now()}.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Agentic AI Assistant Logic
async function generateStrategy() {
    const btn = document.getElementById('btn-generate-strategy');
    const box = document.getElementById('ai-response-box');
    
    if (!btn || !box) return;
    
    btn.disabled = true;
    btn.textContent = "Analyzing...";
    box.innerHTML = `<span style="color: #3B82F6; font-weight: 500;">Agent is synthesizing active dashboard telemetry with CISO matrices. Please wait...</span>`;
    
    try {
        const response = await fetch(`${API_URL}/api/assistant-recommendations`);
        const data = await response.json();
        
        if (response.ok) {
            let formattedText = data.response || "No response generated.";
            
            // Basic formatting for Markdown without external libraries
            formattedText = formattedText.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
            formattedText = formattedText.replace(/\*(.*?)\*/g, '<em>$1</em>');
            formattedText = formattedText.replace(/\n/g, '<br/>');
            
            box.innerHTML = formattedText;
        } else {
            box.innerHTML = `<span class="text-danger">Failed to fetch recommendations: ${data.detail || data.message || 'Unknown error'}</span>`;
        }
    } catch (err) {
        box.innerHTML = `<span class="text-danger">Network Error contacting AI Agent: ${err.message}</span>`;
    } finally {
        btn.disabled = false;
        btn.textContent = "Generate Threat Strategy";
    }
}

// Theme Toggle Logic
function initTheme() {
    const savedTheme = localStorage.getItem('theme') || 'dark'; // dark is default
    if (savedTheme === 'light') {
        document.body.classList.add('light-theme');
        const themeText = document.getElementById('theme-text');
        if (themeText) themeText.textContent = 'Light Theme';
    } else {
        document.body.classList.remove('light-theme');
        const themeText = document.getElementById('theme-text');
        if (themeText) themeText.textContent = 'Dark Theme';
    }
}

function toggleTheme() {
    const isLight = document.body.classList.toggle('light-theme');
    const themeText = document.getElementById('theme-text');
    
    if (isLight) {
        localStorage.setItem('theme', 'light');
        if (themeText) themeText.textContent = 'Light Theme';
    } else {
        localStorage.setItem('theme', 'dark');
        if (themeText) themeText.textContent = 'Dark Theme';
    }
}

// Call initTheme on load
document.addEventListener('DOMContentLoaded', initTheme);
