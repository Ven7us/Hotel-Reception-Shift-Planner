const employeeInput = document.getElementById('employee');
const counter = document.getElementById('name-count');
if (employeeInput && counter) {
  employeeInput.addEventListener('input', () => { counter.textContent = employeeInput.value.length; });
}
