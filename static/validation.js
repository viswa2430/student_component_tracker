/**
 * Generic validator for academic marks
 * @param {string} inputId - The ID of the HTML input
 * @param {number} maxMark - The maximum allowed value
 */
function validateMark(inputId, maxMark = 100) {
    const input = document.getElementById(inputId);
    const value = parseFloat(input.value);

    // Create or find an error message element
    let errorMsg = input.nextElementSibling;
    if (!errorMsg || !errorMsg.classList.contains('validation-error')) {
        errorMsg = document.createElement('small');
        errorMsg.classList.add('validation-error', 'text-danger', 'fw-bold');
        input.parentNode.appendChild(errorMsg);
    }

    // Validation Logic
    if (isNaN(value) || value < 0 || value > maxMark) {
        input.classList.add('is-invalid'); // Bootstrap error class
        input.classList.remove('is-valid');
        errorMsg.innerText = `⚠️ Must be between 0 and ${maxMark}`;
        return false;
    } else {
        input.classList.remove('is-invalid');
        input.classList.add('is-valid'); // Bootstrap success class
        errorMsg.innerText = '';
        return true;
    }
}

// Attach event listeners to all mark inputs automatically
document.addEventListener("DOMContentLoaded", () => {
    const markInputs = {
        'jostel_marks': 15,
        'test_marks': 10,
        'assignment_marks': 10,
        'library_assignment_marks': 5,
        'mid_sem_marks': 30,
        'end_sem_marks': 30
    };

    Object.keys(markInputs).forEach(id => {
        const el = document.getElementById(id);
        if (el) {
            el.addEventListener('input', () => validateMark(id, markInputs[id]));
        }
    });
});