document.addEventListener('DOMContentLoaded', () => {
    AOS.init({ duration: 600, once: true });
    renderSidebar('prediction');
    renderNavbar('Prediction');
    renderFooter();
    lucide.createIcons();

    Chart.defaults.font.family = "'Inter', sans-serif";
    Chart.defaults.color = '#64748b';

    const chartVisitors = new Chart(document.getElementById('chartVisitors'), {
        type: 'line',
        data: {
            labels: ['Jan','Feb','Mar','Apr','May','Jun'],
            datasets: [{
                label: 'Visitors',
                data: [0,0,0,0,0,0],
                borderColor: '#2563eb',
                backgroundColor: 'rgba(37,99,235,0.1)',
                borderWidth: 2,
                tension: 0.4,
                fill: true,
                pointRadius: 4
            }]
        },
        options: {
            responsive: true, maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                y: { beginAtZero: true, grid: { color: '#f1f5f9' } },
                x: { grid: { display: false } }
            }
        }
    });

    const chartRevenue = new Chart(document.getElementById('chartRevenue'), {
        type: 'bar',
        data: {
            labels: ['Jan','Feb','Mar','Apr','May','Jun'],
            datasets: [{
                label: 'Revenue',
                data: [0,0,0,0,0,0],
                backgroundColor: 'rgba(16,185,129,0.7)',
                borderColor: '#10b981',
                borderWidth: 1,
                borderRadius: 4
            }]
        },
        options: {
            responsive: true, maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                y: { beginAtZero: true, grid: { color: '#f1f5f9' } },
                x: { grid: { display: false } }
            }
        }
    });

    const chartGrowth = new Chart(document.getElementById('chartGrowth'), {
        type: 'line',
        data: {
            labels: ['Jan','Feb','Mar','Apr','May','Jun'],
            datasets: [{
                label: 'Growth',
                data: [0,0,0,0,0,0],
                borderColor: '#f97316',
                backgroundColor: 'rgba(249,115,22,0.15)',
                borderWidth: 2,
                tension: 0.4,
                fill: true,
                pointRadius: 3
            }]
        },
        options: {
            responsive: true, maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                y: { beginAtZero: true, grid: { color: '#f1f5f9' } },
                x: { grid: { display: false } }
            }
        }
    });

    const form = document.getElementById('predictionForm');
    const btn = document.getElementById('predictBtn');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        btn.innerHTML = `<i data-lucide="loader-2" class="w-4 h-4 animate-spin"></i> Predicting...`;
        btn.disabled = true;
        lucide.createIcons();

        const payload = {
            destination: document.getElementById('inputDestination').value,
            month: document.getElementById('inputMonth').value,
            year: parseInt(document.getElementById('inputYear').value) || 2027,
            category: document.getElementById('inputCategory').value
        };

        try {
            const res = await fetch('/api/prediction/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': 'Bearer admin_session_token_xyz'
                },
                body: JSON.stringify(payload)
            });

            const data = await res.json();

            if (!data.success) {
                alert('Prediction failed: ' + (data.error || 'Unknown error'));
                resetBtn();
                return;
            }

            const p = data.prediction;

            document.getElementById('kpiVisitors').innerText = p.expectedVisitors.toLocaleString();
            document.getElementById('kpiRevenue').innerText = '\u20B9' + p.expectedRevenue.toLocaleString();
            document.getElementById('kpiGrowth').innerText = (p.growth >= 0 ? '+' : '') + p.growth + '%';
            document.getElementById('kpiConfidence').innerText = p.confidence + '%';

            document.getElementById('kpiGrowth').className = (p.growth >= 0 ? 'text-emerald-600' : 'text-red-600') + ' text-2xl font-bold';

            if (data.trend && data.trend.length) {
                const labels = data.trend.map(t => t.month);
                const visitors = data.trend.map(t => t.visitors);

                chartVisitors.data.labels = labels;
                chartVisitors.data.datasets[0].data = visitors;
                chartVisitors.update();

                chartRevenue.data.labels = labels;
                chartRevenue.data.datasets[0].data = data.trend.map((_, i) => Math.round(p.expectedRevenue * (1 + (p.growth / 100) * (i / 6))));
                chartRevenue.update();

                chartGrowth.data.labels = labels;
                chartGrowth.data.datasets[0].data = data.trend.map((t, i) => {
                    const base = data.trend[0].visitors || 1;
                    return Math.round(((t.visitors - base) / base) * 100);
                });
                chartGrowth.update();
            }

            const recsCard = document.getElementById('recommendationsCard');
            const recsList = document.getElementById('recommendationsList');
            if (data.recommendations && data.recommendations.length) {
                recsCard.classList.remove('hidden');
                recsList.innerHTML = data.recommendations.map(rec =>
                    `<div class="flex items-start gap-3 p-3 bg-orange-50 rounded-xl border border-orange-100">
                        <i data-lucide="check-circle-2" class="w-5 h-5 text-accent flex-shrink-0 mt-0.5"></i>
                        <p class="text-sm text-gray-700">${rec}</p>
                    </div>`
                ).join('');
                lucide.createIcons();
            } else {
                recsCard.classList.add('hidden');
            }

            if (data.prediction) {
                saveToHistory(payload, data.prediction);
            }

        } catch (err) {
            console.error('Prediction error:', err);
            alert('Failed to connect to prediction server.');
        }

        resetBtn();
    });

    function resetBtn() {
        btn.innerHTML = `<i data-lucide="cpu" class="w-4 h-4"></i> Predict`;
        btn.disabled = false;
        lucide.createIcons();
    }

    function saveToHistory(input, pred) {
        const tbody = document.getElementById('historyTableBody');
        const row = document.createElement('tr');
        row.className = 'border-b border-gray-100 hover:bg-gray-50';
        row.innerHTML = `
            <td class="px-4 py-3 font-medium text-gray-800">${input.destination}</td>
            <td class="px-4 py-3 text-gray-600">${input.month}</td>
            <td class="px-4 py-3 text-gray-600">${input.year}</td>
            <td class="px-4 py-3 text-gray-600">${pred.expectedVisitors.toLocaleString()}</td>
            <td class="px-4 py-3 text-gray-600">\u20B9${pred.expectedRevenue.toLocaleString()}</td>
            <td class="px-4 py-3 ${pred.growth >= 0 ? 'text-emerald-600' : 'text-red-600'}">${pred.growth >= 0 ? '+' : ''}${pred.growth}%</td>
            <td class="px-4 py-3 text-gray-600">${pred.confidence}%</td>
        `;
        tbody.prepend(row);
    }
});
