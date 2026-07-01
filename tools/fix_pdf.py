import re

with open('static/app.js', 'r') as f:
    js = f.read()

# Fix html2pdf options
old_pdf_options = """            const opt = {
                margin:       [10, 0, 10, 0],
                filename:     'rhode_skin_diagnostic.pdf',
                image:        { type: 'jpeg', quality: 0.98 },
                html2canvas:  { 
                    scale: 2, 
                    useCORS: true, 
                    scrollY: 0,
                    windowWidth: element.scrollWidth,
                    windowHeight: element.scrollHeight
                },
                jsPDF:        { unit: 'mm', format: 'a4', orientation: 'portrait' },
                pagebreak:    { mode: ['avoid-all', 'css', 'legacy'] }
            };"""

new_pdf_options = """            // Temporarily lock width to force a desktop layout for the PDF screenshot
            const originalWidth = element.style.width;
            const originalMaxWidth = element.style.maxWidth;
            const originalMargin = element.style.margin;
            element.style.width = '800px';
            element.style.maxWidth = '800px';
            element.style.margin = '0 auto';
            element.style.padding = '20px';

            const opt = {
                margin:       [15, 15, 15, 15],
                filename:     'rhode_skin_diagnostic.pdf',
                image:        { type: 'jpeg', quality: 1.0 },
                html2canvas:  { 
                    scale: 2, 
                    useCORS: true, 
                    scrollY: 0,
                    windowWidth: 800
                },
                jsPDF:        { unit: 'mm', format: 'a4', orientation: 'portrait' },
                pagebreak:    { mode: ['avoid-all', 'css', 'legacy'] }
            };"""

js = js.replace(old_pdf_options, new_pdf_options)

# Restore inline styles after PDF generation
old_restore = """            html2pdf().set(opt).from(element).save().then(() => {
                // Restore the button and scroll position
                this.style.display = 'inline-block';
                window.scrollTo(0, originalScroll);
            });"""

new_restore = """            html2pdf().set(opt).from(element).save().then(() => {
                // Restore the button, styles and scroll position
                element.style.width = originalWidth;
                element.style.maxWidth = originalMaxWidth;
                element.style.margin = originalMargin;
                element.style.padding = '';
                this.style.display = 'inline-block';
                window.scrollTo(0, originalScroll);
            });"""

js = js.replace(old_restore, new_restore)

with open('static/app.js', 'w') as f:
    f.write(js)

with open('static/style.css', 'r') as f:
    css = f.read()

# Replace CSS Grid with Flexbox
old_grid = """.catalog-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 30px;
    margin-bottom: 40px;
}

@media (max-width: 800px) {
    .catalog-grid {
        grid-template-columns: 1fr;
    }
}"""

new_grid = """.catalog-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 30px;
    margin-bottom: 40px;
    justify-content: center;
}

.catalog-card {
    flex: 1 1 calc(50% - 15px);
    min-width: 250px;
    box-sizing: border-box;
}

@media (max-width: 800px) {
    .catalog-card {
        flex: 1 1 100%;
    }
}"""

if old_grid in css:
    css = css.replace(old_grid, new_grid)
else:
    print("Could not find exact catalog-grid CSS block to replace. Appending it...")
    css += "\n\n" + new_grid

with open('static/style.css', 'w') as f:
    f.write(css)

print("Updated app.js and style.css for PDF fixes")
