// ========== GRÁFICOS ==========
// Datos de ejemplo para los gráficos
const docTypeData = {
    labels: ['Facturas', 'Recibos', 'Cotizaciones', 'Otros'],
    datasets: [{
        data: [45, 30, 15, 10],
        backgroundColor: [
            '#4361ee',
            '#4cc9f0',
            '#f72585',
            '#7209b7'
        ],
        borderWidth: 0
    }]
};

const trendData = {
    labels: ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul'],
    datasets: [{
        label: 'Facturas',
        data: [65, 59, 80, 81, 56, 55, 70],
        backgroundColor: 'rgba(67, 97, 238, 0.1)',
        borderColor: '#4361ee',
        borderWidth: 3,
        tension: 0.4,
        fill: true
    }, {
        label: 'Recibos',
        data: [28, 48, 40, 19, 86, 27, 45],
        backgroundColor: 'rgba(76, 201, 240, 0.1)',
        borderColor: '#4cc9f0',
        borderWidth: 3,
        tension: 0.4,
        fill: true
    }, {
        label: 'Cotizaciones',
        data: [35, 25, 45, 30, 40, 35, 25],
        backgroundColor: 'rgba(247, 37, 133, 0.1)',
        borderColor: '#f72585',
        borderWidth: 3,
        tension: 0.4,
        fill: true
    }]
};

// Variables globales para los gráficos
let docTypeChart, trendChart;

// Inicializar gráficos
function initializeCharts() {
    // Gráfico de distribución por tipo de documento
    const docTypeCtx = document.getElementById('docTypeChart').getContext('2d');
    docTypeChart = new Chart(docTypeCtx, {
        type: 'doughnut',
        data: docTypeData,
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '65%',
            plugins: {
                legend: {
                    position: 'bottom' ,
                    labels: {
                        padding: 20,
                        usePointStyle: true,
                        pointStyle: 'circle',
                        boxWidth: window.innerWidth <= 768 ? 10 : 12
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const label = context.label || '';
                            const value = context.raw || 0;
                            const total = context.dataset.data.reduce((a, b) => a + b, 0);
                            const percentage = Math.round((value / total) * 100);
                            return `${label}: ${value} (${percentage}%)`;
                        }
                    }
                }
            }
        }
    });
    
    // Gráfico de tendencia mensual
    const trendCtx = document.getElementById('trendChart').getContext('2d');
    trendChart = new Chart(trendCtx, {
        type: 'line',
        data: trendData,
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom' ,
                    labels: {
                        padding: 15,
                        usePointStyle: true,
                        pointStyle: 'circle',
                        boxWidth: window.innerWidth <= 768 ? 8 : 10
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        drawBorder: false
                    },
                    ticks: {
                        precision: 0
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            }
        }
    });
}

// ========== FUNCIONALIDADES ==========
// Función para mostrar notificación
function showNotification(message, duration = 3000) {
    const notification = document.getElementById('notification');
    const messageElement = document.getElementById('notificationMessage');
    
    messageElement.textContent = message;
    notification.classList.add('show');
    
    setTimeout(() => {
        notification.classList.remove('show');
    }, duration);
}

// Función para filtrar actividad
function filterActivity() {
    const filterValue = document.getElementById('activityFilter').value;
    const searchValue = document.getElementById('activitySearch').value.toLowerCase();
    const activityItems = document.querySelectorAll('.activity-item');
    let visibleItems = 0;
    
    activityItems.forEach(item => {
        const type = item.getAttribute('data-type');
        const title = item.querySelector('.activity-title').textContent.toLowerCase();
        const company = item.querySelector('.activity-meta span:first-child').textContent.toLowerCase();
        
        const typeMatch = filterValue === 'all' || type === filterValue;
        const searchMatch = searchValue === '' || 
            title.includes(searchValue) || 
            company.includes(searchValue);
        
        if (typeMatch && searchMatch) {
            item.style.display = 'flex';
            visibleItems++;
        } else {
            item.style.display = 'none';
        }
    });
    
    // Mostrar estado vacío si no hay resultados
    const activityList = document.getElementById('activityList');
    let emptyState = activityList.querySelector('.empty-state');
    
    if (visibleItems === 0) {
        if (!emptyState) {
            emptyState = document.createElement('div');
            emptyState.className = 'empty-state';
            emptyState.innerHTML = `
                <i class="fas fa-search"></i>
                <h3>No se encontraron resultados</h3>
                <p>Intenta con otros términos de búsqueda o ajusta los filtros</p>
            `;
            activityList.appendChild(emptyState);
        }
    } else if (emptyState) {
        emptyState.remove();
    }
}

// Función para actualizar datos en tiempo real
function updateRealTimeData() {
    // Simular carga
    const cards = document.querySelectorAll('.stat-card');
    cards.forEach(card => {
        const valueElement = card.querySelector('.stat-card-value');
        valueElement.innerHTML = '<span class="loading"></span>';
    });
    
    // Simular delay de red
    setTimeout(() => {
        document.querySelectorAll('.stat-card-value').forEach(card => {
            const currentValue = parseInt(card.textContent.replace(/,/g, '') || '0');
            const randomChange = Math.floor(Math.random() * 10) - 2;
            const newValue = Math.max(0, currentValue + randomChange);
            card.textContent = newValue.toLocaleString();
        });
        
        // Actualizar gráficos con datos aleatorios
        if (docTypeChart) {
            docTypeChart.data.datasets[0].data = [
                Math.floor(Math.random() * 50) + 30,
                Math.floor(Math.random() * 40) + 20,
                Math.floor(Math.random() * 30) + 10,
                Math.floor(Math.random() * 20) + 5
            ];
            docTypeChart.update('none');
        }
        
        if (trendChart) {
            trendChart.data.datasets.forEach(dataset => {
                dataset.data = dataset.data.map(() => Math.floor(Math.random() * 100) + 10);
            });
            trendChart.update('none');
        }
        
        showNotification('Datos actualizados correctamente');
    }, 1500);
}

// ========== SIDEBAR MÓVIL ==========
function initMobileMenu() {
    const sidebar = document.querySelector('.sidebar');
    const logo = document.querySelector('.logo');
    
    // Crear overlay si no existe
    let overlay = document.querySelector('.sidebar-overlay');
    if (!overlay && window.innerWidth <= 768) {
        overlay = document.createElement('div');
        overlay.className = 'sidebar-overlay';
        document.body.appendChild(overlay);
        
        overlay.addEventListener('click', function() {
            sidebar.classList.remove('active');
        });
    }
    
    if (window.innerWidth <= 768) {
        sidebar.classList.remove('active');
        
        logo.addEventListener('click', function(e) {
            e.stopPropagation();
            sidebar.classList.toggle('active');
        });
        
        // Cerrar sidebar al hacer click en enlaces
        document.querySelectorAll('.nav-links a').forEach(link => {
            link.addEventListener('click', function() {
                sidebar.classList.remove('active');
            });
        });
    } else {
        sidebar.classList.add('active');
        if (overlay) overlay.remove();
    }
}

// ========== EVENT LISTENERS ==========
document.addEventListener('DOMContentLoaded', function() {
    // Inicializar gráficos
    initializeCharts();
    
    // Inicializar menú móvil
    initMobileMenu();
    
    // Configurar event listeners
    document.getElementById('activityFilter').addEventListener('change', filterActivity);
    document.getElementById('activitySearch').addEventListener('input', filterActivity);
    document.getElementById('timeRange').addEventListener('change', function() {
        showNotification(`Período cambiado a: ${this.options[this.selectedIndex].text}`);
    });
    document.getElementById('docTypeFilter').addEventListener('change', function() {
        showNotification(`Filtro aplicado: ${this.options[this.selectedIndex].text}`);
    });
    
    // Simular actualización de datos en tiempo real cada 30 segundos
    setInterval(updateRealTimeData, 30000);
    
    // Mostrar notificación de bienvenida
    setTimeout(() => {
        showNotification('Bienvenido al Dashboard de FacturaFlow');
    }, 1000);
});

// Redimensionar gráficos y sidebar en ventana
window.addEventListener('resize', function() {
    initMobileMenu();
    if (docTypeChart) docTypeChart.resize();
    if (trendChart) trendChart.resize();
}); 