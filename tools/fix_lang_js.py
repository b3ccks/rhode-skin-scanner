with open('static/app.js', 'r') as f:
    js = f.read()

# Replace button active state logic with dropdown logic
old_logic = """    // Update Language Selectors
    document.querySelectorAll('.lang-btn').forEach(btn => {
        if (btn.getAttribute('data-lang') === lang) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });"""

new_logic = """    // Sync dropdown state if changed programmatically
    const dropdown = document.getElementById('lang-dropdown');
    if (dropdown && dropdown.value !== lang) {
        dropdown.value = lang;
    }"""

js = js.replace(old_logic, new_logic)

# Replace button event listeners with dropdown listener
old_listeners = """// Add event listeners to language buttons
document.querySelectorAll('.lang-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
        applyTranslations(e.target.getAttribute('data-lang'));
    });
});"""

new_listeners = """// Add event listener to language dropdown
const langDropdown = document.getElementById('lang-dropdown');
if (langDropdown) {
    langDropdown.addEventListener('change', (e) => {
        applyTranslations(e.target.value);
    });
}"""

js = js.replace(old_listeners, new_listeners)

with open('static/app.js', 'w') as f:
    f.write(js)

print("Updated app.js for dropdown logic")
