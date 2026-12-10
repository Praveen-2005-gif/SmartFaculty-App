function initDashboardCharts(slotLabels, slotProbs, weeklyTrend) {
    const slotCtx = document.getElementById('slotChart');
    const trendCtx = document.getElementById('trendChart');

    if (slotCtx && typeof Chart !== 'undefined') {
        new Chart(slotCtx, {
            type: 'bar',
            data: {
                labels: slotLabels,
                datasets: [{
                    label: 'Predicted Availability (%)',
                    data: slotProbs,
                    backgroundColor: slotProbs.map(p => p >= 60 ? '#10b981' : '#f59e0b'),
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                scales: { y: { beginAtZero: true, max: 100 } }
            }
        });
    }

    if (trendCtx && typeof Chart !== 'undefined') {
        new Chart(trendCtx, {
            type: 'line',
            data: {
                labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
                datasets: [{
                    label: 'Avg Free Probability (%)',
                    data: weeklyTrend,
                    borderColor: '#3b82f6',
                    tension: 0.3,
                    fill: true,
                    backgroundColor: 'rgba(59, 130, 246, 0.1)'
                }]
            },
            options: {
                responsive: true,
                scales: { y: { beginAtZero: true, max: 100 } }
            }
        });
    }
}