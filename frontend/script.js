document.addEventListener('DOMContentLoaded', () => {

    // Helper function for view switching
    const sidebarItems = document.querySelectorAll('.sidebar-nav li');
    const mainViews = document.querySelectorAll('.main-view');

    sidebarItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const view = item.getAttribute('data-view');
            
            sidebarItems.forEach(li => li.classList.remove('active'));
            item.classList.add('active');

            mainViews.forEach(v => v.style.display = 'none');
            document.getElementById(view + '-view').style.display = 'block';

            if (view === 'dashboard') {
                renderDashboard();
            }
        });
    });

    function renderDashboard() {
        fetch('http://127.0.0.1:5000/api/dashboard_data')
            .then(response => {
                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }
                return response.json();
            })
            .then(data => {
                const totalCasesDiv = document.querySelector('.summary-item:nth-child(1)');
                const activeCasesDiv = document.querySelector('.summary-item:nth-child(2)');
                const resolvedCasesDiv = document.querySelector('.summary-item:nth-child(3)');

                if (totalCasesDiv) {
                    totalCasesDiv.querySelector('.summary-value').textContent = data.case_summary.total.toLocaleString();
                }
                if (activeCasesDiv) {
                    activeCasesDiv.querySelector('.summary-value').textContent = data.case_summary.active.toLocaleString();
                }
                if (resolvedCasesDiv) {
                    resolvedCasesDiv.querySelector('.summary-value').textContent = data.case_summary.resolved.toLocaleString();
                }
                
                function createOrUpdateChart(chartId, config) {
                    const existingChart = Chart.getChart(chartId);
                    if (existingChart) {
                        existingChart.destroy();
                    }
                    const ctx = document.getElementById(chartId).getContext('2d');
                    return new Chart(ctx, config);
                }

                createOrUpdateChart('annualChart', {
                    type: 'line',
                    data: {
                        labels: data.annual_cases.labels,
                        datasets: [{
                            label: 'Annual Cases',
                            data: data.annual_cases.data,
                            borderColor: '#3f51b5',
                            backgroundColor: 'rgba(63, 81, 181, 0.1)',
                            fill: true,
                            tension: 0.4
                        }]
                    },
                    options: { responsive: true, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true } } }
                });

                createOrUpdateChart('severityChart', {
                    type: 'pie',
                    data: {
                        labels: data.cases_by_severity.labels,
                        datasets: [{
                            data: data.cases_by_severity.data,
                            backgroundColor: ['#3f51b5', '#64b5f6', '#ffb74d'],
                        }]
                    },
                    options: { responsive: true, plugins: { legend: { display: false } } }
                });

                createOrUpdateChart('ageGroupChart', {
                    type: 'bar',
                    data: {
                        labels: data.cases_by_age_group.labels,
                        datasets: [{
                            label: 'Cases by Age Group',
                            data: data.cases_by_age_group.data,
                            backgroundColor: '#3f51b5',
                            borderRadius: 5
                        }]
                    },
                    options: { responsive: true, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true } } }
                });
            })
            .catch(error => console.error('Error fetching dashboard data:', error));
    }

    const predictionForm = document.getElementById('prediction-form');
    if (predictionForm) {
        predictionForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const formData = {
                feature1: parseFloat(document.getElementById('feature1').value),
                feature2: parseFloat(document.getElementById('feature2').value),
                feature3: parseFloat(document.getElementById('feature3').value),
            };

            fetch('http://127.0.0.1:5000/api/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            })
            .then(response => response.json())
            .then(data => {
                const outputDiv = document.getElementById('prediction-output');
                if (data.prediction === 1) {
                    outputDiv.textContent = 'Prediction: Likely to have Thalassemia';
                    outputDiv.style.color = 'red';
                } else {
                    outputDiv.textContent = 'Prediction: Not likely to have Thalassemia';
                    outputDiv.style.color = 'green';
                }
            })
            .catch(error => console.error('Error during prediction:', error));
        });
    }

    const chatForm = document.getElementById('chat-form');
    if (chatForm) {
        chatForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const chatInput = document.getElementById('chat-input');
            const userQuery = chatInput.value;
            const chatWindow = document.getElementById('chat-window');

            chatWindow.innerHTML += `<p><strong>You:</strong> ${userQuery}</p>`;

            fetch('http://127.0.0.1:5000/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query: userQuery })
            })
            .then(response => response.json())
            .then(data => {
                chatWindow.innerHTML += `<p><strong>Bot:</strong> ${data.response}</p>`;
                chatWindow.scrollTop = chatWindow.scrollHeight;
                chatInput.value = '';
            })
            .catch(error => console.error('Error talking to chatbot:', error));
        });
    }

    renderDashboard();

});