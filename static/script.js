// ═══════════════════════════════════════════
// KRISHI MITRA — Client-Side JavaScript
// ═══════════════════════════════════════════

/**
 * Fetch weather data for the entered district and
 * auto-fill Temperature, Humidity, and Rainfall fields.
 */
function fetchWeather() {
    const districtInput = document.getElementById('district');
    const district = districtInput.value.trim();

    if (!district) {
        districtInput.focus();
        districtInput.style.borderColor = '#D32F2F';
        setTimeout(() => { districtInput.style.borderColor = ''; }, 2000);
        return;
    }

    const btn        = document.getElementById('fetch-weather-btn');
    const btnText    = btn.querySelector('.btn-text');
    const spinner    = document.getElementById('weather-spinner');
    const statusEl   = document.getElementById('weather-status');

    // Show loading state
    btnText.textContent = 'Fetching...';
    spinner.classList.remove('hidden');
    btn.disabled = true;
    btn.style.opacity = '0.7';
    statusEl.textContent = '';
    statusEl.className = 'weather-status';

    fetch('/get-weather?district=' + encodeURIComponent(district))
        .then(function (response) {
            return response.json().then(function (data) {
                return { ok: response.ok, data: data };
            });
        })
        .then(function (result) {
            if (result.ok) {
                // Fill fields
                setAutoField('temperature', result.data.temperature, 'check-temp');
                setAutoField('humidity',    result.data.humidity,    'check-humidity');
                setAutoField('rainfall',    result.data.rainfall,    'check-rainfall');

                statusEl.textContent = '✓ Weather data loaded!';
                statusEl.className = 'weather-status success';
            } else {
                showWeatherError(statusEl, result.data.error || 'Could not fetch weather.');
            }
        })
        .catch(function () {
            showWeatherError(statusEl, 'Could not fetch weather. Please enter values manually.');
        })
        .finally(function () {
            // Reset button
            btnText.textContent = btn.getAttribute('data-original-text') || 'Fetch Weather';
            spinner.classList.add('hidden');
            btn.disabled = false;
            btn.style.opacity = '1';
        });
}


/**
 * Handle form submissions with loading state
 */
document.addEventListener('DOMContentLoaded', function() {
    const mainForm = document.getElementById('prediction-form');
    const yieldForm = document.getElementById('yield-form');

    function handleFormSubmission(form, btnId) {
        if (!form) return;
        form.addEventListener('submit', function() {
            const btn = document.getElementById(btnId);
            if (btn) {
                const text = btn.querySelector('.btn-text');
                const loader = btn.querySelector('.btn-loader');
                if (text) text.textContent = 'Processing...';
                if (loader) loader.classList.remove('hidden');
                btn.disabled = true;
                btn.style.opacity = '0.7';
            }
        });
    }

    handleFormSubmission(mainForm, 'submit-btn');
    handleFormSubmission(yieldForm, 'yield-submit-btn');
    
    // Set original text for weather btn
    const weatherBtn = document.getElementById('fetch-weather-btn');
    if (weatherBtn) {
        const text = weatherBtn.querySelector('.btn-text');
        if (text) weatherBtn.setAttribute('data-original-text', text.textContent);
    }
});


/**
 * Set a field's value and visually mark it as auto-filled.
 */
function setAutoField(fieldId, value, checkId) {
    var field = document.getElementById(fieldId);
    if (!field) return;

    field.value = value;
    field.classList.add('autofilled');

    // Show green checkmark
    var check = document.getElementById(checkId);
    if (check) {
        check.classList.remove('hidden');
        check.classList.add('visible');
    }

    // Remove autofill styling on manual edit
    field.addEventListener('input', function handler() {
        field.classList.remove('autofilled');
        if (check) {
            check.classList.remove('visible');
            check.classList.add('hidden');
        }
        field.removeEventListener('input', handler);
    });
}


/**
 * Display a weather fetch error message.
 */
function showWeatherError(statusEl, message) {
    statusEl.textContent = '✗ ' + message;
    statusEl.className = 'weather-status error';
}
