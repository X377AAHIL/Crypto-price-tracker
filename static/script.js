let currentCoin = 'bitcoin';
let chart = null;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    loadCoinData('bitcoin');
    document.getElementById('coin-select').addEventListener('change', function(e) {
        currentCoin = e.target.value;
        loadCoinData(currentCoin);
    });
});

// Load coin data from API
function loadCoinData(coinId) {
    fetch(`/api/price/${coinId}`)
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert('Error loading data: ' + data.error);
                return;
            }

            // Update price info
            document.getElementById('coin-name').textContent = data.name;
            document.getElementById('coin-symbol').textContent = data.symbol.toUpperCase();
            document.getElementById('current-price').textContent = `$${data.price.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
            
            const changeElement = document.getElementById('change-24h');
            const changeValue = parseFloat(data.change_24h);
            changeElement.textContent = `${changeValue > 0 ? '+' : ''}${changeValue.toFixed(2)}%`;
            
            const changeDiv = changeElement.closest('.change');
            if (changeValue >= 0) {
                changeDiv.classList.remove('negative');
                changeDiv.classList.add('positive');
            } else {
                changeDiv.classList.remove('positive');
                changeDiv.classList.add('negative');
            }

            document.getElementById('market-cap').textContent = `$${(data.market_cap / 1e9).toFixed(2)}B`;

            // Update chart
            updateChart(data.prices, data.name);
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Failed to load data');
        });
}

// Update or create chart
function updateChart(prices, coinName) {
    const ctx = document.getElementById('priceChart').getContext('2d');
    
    if (chart) {
        chart.destroy();
    }

    const chartColor = prices[prices.length - 1] >= prices[0] ? '#10b981' : '#ef4444';

    chart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: Array.from({length: prices.length}, (_, i) => i),
            datasets: [{
                label: `${coinName} Price (USD)`,
                data: prices,
                borderColor: chartColor,
                backgroundColor: chartColor + '20',
                tension: 0.4,
                fill: true,
                pointRadius: 0,
                pointHoverRadius: 5,
                borderWidth: 3
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: true,
                    labels: {
                        font: { size: 12 },
                        padding: 15
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: false,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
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

// Portfolio Modal Functions
function openAddPortfolio() {
    document.getElementById('portfolioModal').style.display = 'block';
    document.getElementById('portfolioAmount').value = '';
    document.getElementById('portfolioAmount').focus();
}

function closeAddPortfolio() {
    document.getElementById('portfolioModal').style.display = 'none';
}

function addToPortfolio() {
    const amount = parseFloat(document.getElementById('portfolioAmount').value);
    
    if (!amount || amount <= 0) {
        alert('Please enter a valid amount');
        return;
    }

    fetch('/api/portfolio', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            coin_id: currentCoin,
            amount: amount
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert(`✅ Added ${amount} ${currentCoin} to portfolio!`);
            closeAddPortfolio();
        } else {
            alert('Error adding to portfolio');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Failed to add to portfolio');
    });
}

function viewPortfolio() {
    fetch('/api/portfolio')
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert('Error loading portfolio: ' + data.error);
                return;
            }

            let html = '';
            
            if (Object.keys(data.portfolio).length === 0) {
                html = '<div class="empty-portfolio">📭 Your portfolio is empty. Add some coins!</div>';
            } else {
                for (const [coinId, coinData] of Object.entries(data.portfolio)) {
                    html += `
                        <div class="portfolio-item">
                            <div>
                                <div class="portfolio-item-name">${coinData.name} (${coinData.symbol.toUpperCase()})</div>
                                <div style="font-size: 0.9em; color: #999;">
                                    ${coinData.amount.toFixed(4)} @ $${coinData.price.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                                </div>
                            </div>
                            <div class="portfolio-item-value">$${coinData.value.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</div>
                        </div>
                    `;
                }
                
                html += `<div class="total-portfolio">💰 Total Portfolio: $${data.total_value.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</div>`;
            }

            document.getElementById('portfolioContent').innerHTML = html;
            document.getElementById('portfolioViewModal').style.display = 'block';
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Failed to load portfolio');
        });
}

function closePortfolioView() {
    document.getElementById('portfolioViewModal').style.display = 'none';
}

// Close modal when clicking outside
window.onclick = function(event) {
    let modal = document.getElementById('portfolioModal');
    if (event.target == modal) {
        modal.style.display = 'none';
    }

    modal = document.getElementById('portfolioViewModal');
    if (event.target == modal) {
        modal.style.display = 'none';
    }
}
