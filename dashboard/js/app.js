let charts = [];

async function readJson(path) {
  const response = await fetch(path + "?v=10", { cache: "no-store" });
  if (!response.ok) {
    throw new Error("Unable to load " + path);
  }
  return response.json();
}

function money(value) {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    maximumFractionDigits: 0
  }).format(Number(value || 0));
}

function numberValue(value) {
  return new Intl.NumberFormat("en-US", {
    maximumFractionDigits: 0
  }).format(Number(value || 0));
}

function shortMoney(value) {
  const amount = Number(value || 0);
  if (Math.abs(amount) >= 1000000) return (amount / 1000000).toFixed(1) + "M";
  if (Math.abs(amount) >= 1000) return (amount / 1000).toFixed(1) + "K";
  return numberValue(amount);
}

function clearCharts() {
  charts.forEach((chart) => chart.destroy());
  charts = [];
}

function chartBaseOptions() {
  return {
    responsive: true,
    maintainAspectRatio: false,
    animation: false,
    resizeDelay: 0,
    plugins: {
      legend: {
        labels: {
          color: "#f8fafc",
          boxWidth: 16
        }
      },
      tooltip: {
        backgroundColor: "rgba(7, 17, 31, 0.96)",
        titleColor: "#ffffff",
        bodyColor: "#f8fafc"
      }
    },
    scales: {
      x: {
        ticks: {
          color: "#d1d9e6",
          autoSkip: true,
          maxRotation: 0,
          minRotation: 0,
          maxTicksLimit: 8
        },
        grid: {
          color: "rgba(255,255,255,0.05)"
        }
      },
      y: {
        ticks: {
          color: "#d1d9e6"
        },
        grid: {
          color: "rgba(255,255,255,0.06)"
        }
      }
    }
  };
}

function setSummary(summary) {
  document.getElementById("totalRevenue").textContent = money(summary.total_revenue);
  document.getElementById("totalExpense").textContent = money(summary.total_expense);
  document.getElementById("netContribution").textContent = money(summary.net_contribution);
  document.getElementById("anomalyCount").textContent = numberValue(summary.anomaly_count);
  document.getElementById("highRiskCount").textContent = numberValue(summary.high_risk_count);
  document.getElementById("accountCount").textContent = numberValue(summary.account_count);
}

function setQuality(rows) {
  const container = document.getElementById("qualitySummary");
  container.innerHTML = "";

  rows.forEach((row) => {
    const element = document.createElement("div");
    element.className = "quality-row";
    element.innerHTML = `
      <div class="quality-label">${row.check_name}</div>
      <div class="quality-status">${row.status} (${row.issue_count})</div>
    `;
    container.appendChild(element);
  });
}

function setRiskTable(rows) {
  const body = document.getElementById("riskTableBody");
  body.innerHTML = "";

  rows.slice(0, 12).forEach((row) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${row.account_id}</td>
      <td>${row.customer_name}</td>
      <td>${row.branch}</td>
      <td>${row.segment}</td>
      <td><span class="status-pill">${Number(row.risk_score).toFixed(1)}</span></td>
      <td>${row.delinquency_days} days</td>
      <td>${(Number(row.utilization_rate) * 100).toFixed(1)}%</td>
      <td>${row.alert_reason}</td>
    `;
    body.appendChild(tr);
  });
}

function buildMonthlyContributionChart(rows) {
  const sortedRows = rows
    .map((row) => ({
      year_month: String(row.year_month || "").trim(),
      actual: Number(row.net_contribution || 0),
      expected: Number(row.expected_net_contribution || 0)
    }))
    .filter((row) => row.year_month)
    .sort((a, b) => a.year_month.localeCompare(b.year_month))
    .slice(0, 12);

  const options = chartBaseOptions();
  options.scales.y.beginAtZero = true;
  options.scales.y.ticks.callback = function(value) {
    return shortMoney(value);
  };

  const chart = new Chart(document.getElementById("monthlyContributionChart"), {
    type: "bar",
    data: {
      labels: sortedRows.map((row) => row.year_month),
      datasets: [
        {
          label: "Actual Net Contribution",
          data: sortedRows.map((row) => row.actual),
          backgroundColor: "#38bdf8",
          borderRadius: 6,
          maxBarThickness: 22,
          categoryPercentage: 0.7,
          barPercentage: 0.8
        },
        {
          label: "Expected Net Contribution",
          data: sortedRows.map((row) => row.expected),
          backgroundColor: "#a78bfa",
          borderRadius: 6,
          maxBarThickness: 22,
          categoryPercentage: 0.7,
          barPercentage: 0.8
        }
      ]
    },
    options
  });

  charts.push(chart);
}

function buildRiskBandChart(rows) {
  const chart = new Chart(document.getElementById("riskBandChart"), {
    type: "doughnut",
    data: {
      labels: rows.map((row) => row.risk_band),
      datasets: [
        {
          data: rows.map((row) => Number(row.account_count || 0)),
          backgroundColor: ["#fb7185", "#f59e0b", "#34d399"],
          borderWidth: 0
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      animation: false,
      plugins: {
        legend: {
          position: "top",
          labels: {
            color: "#f8fafc"
          }
        }
      },
      cutout: "58%"
    }
  });

  charts.push(chart);
}

function buildBranchRevenueChart(rows) {
  const sortedRows = [...rows].sort((a, b) => Number(b.total_revenue) - Number(a.total_revenue));

  const options = chartBaseOptions();
  options.indexAxis = "y";
  options.plugins.legend.display = false;
  options.scales.x.beginAtZero = true;
  options.scales.x.ticks.callback = function(value) {
    return shortMoney(value);
  };

  const chart = new Chart(document.getElementById("branchRevenueChart"), {
    type: "bar",
    data: {
      labels: sortedRows.map((row) => row.branch),
      datasets: [
        {
          data: sortedRows.map((row) => Number(row.total_revenue || 0)),
          backgroundColor: "#38bdf8",
          borderRadius: 8,
          barThickness: 18
        }
      ]
    },
    options
  });

  charts.push(chart);
}

function buildBranchRiskChart(rows) {
  const chart = new Chart(document.getElementById("branchRiskChart"), {
    type: "radar",
    data: {
      labels: rows.map((row) => row.branch),
      datasets: [
        {
          label: "Average Risk Score",
          data: rows.map((row) => Number(row.avg_risk_score || 0)),
          borderColor: "#f59e0b",
          backgroundColor: "rgba(245, 158, 11, 0.22)",
          pointBackgroundColor: "#f59e0b",
          pointRadius: 4
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      animation: false,
      scales: {
        r: {
          angleLines: { color: "rgba(255,255,255,0.08)" },
          grid: { color: "rgba(255,255,255,0.08)" },
          pointLabels: {
            color: "#d1d9e6",
            font: { size: 12 }
          },
          ticks: {
            color: "#d1d9e6",
            backdropColor: "transparent"
          }
        }
      },
      plugins: {
        legend: {
          labels: {
            color: "#f8fafc"
          }
        }
      }
    }
  });

  charts.push(chart);
}

async function loadDashboard() {
  try {
    clearCharts();

    const [
      summary,
      monthlyForecast,
      anomalyDistribution,
      branchPerformance,
      highRiskAccounts,
      dataQuality
    ] = await Promise.all([
      readJson("data/summary.json"),
      readJson("data/monthly_forecast.json"),
      readJson("data/anomaly_distribution.json"),
      readJson("data/branch_performance.json"),
      readJson("data/high_risk_accounts.json"),
      readJson("data/data_quality.json")
    ]);

    setSummary(summary);
    setQuality(dataQuality);
    setRiskTable(highRiskAccounts);

    buildMonthlyContributionChart(monthlyForecast);
    buildRiskBandChart(anomalyDistribution);
    buildBranchRevenueChart(branchPerformance);
    buildBranchRiskChart(branchPerformance);
  } catch (error) {
    console.error(error);
    document.body.innerHTML = `
      <div style="padding:40px;color:white;font-family:Arial,Helvetica,sans-serif;">
        <h2>Dashboard could not load</h2>
        <p>${error.message}</p>
      </div>
    `;
  }
}

window.addEventListener("load", loadDashboard);
window.addEventListener("resize", () => {
  charts.forEach((chart) => chart.resize());
});