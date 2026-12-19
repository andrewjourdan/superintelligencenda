// Tailwind CSS build configuration for assets/site.css.
// Same theme the page used to pass to the Tailwind CDN at runtime.
// After adding or changing Tailwind classes in index.html, app.js or mode-c.js, run: npm run build:css
/** @type {import('tailwindcss').Config} */
module.exports = {
    content: ['./index.html', './app.js', './mode-c.js'],
    theme: {
        extend: {
            fontFamily: {
                sans: ['Inter', 'sans-serif'],
                serif: ['"Libre Baskerville"', 'Georgia', 'serif'],
                mono: ['"JetBrains Mono"', 'monospace'],
                script: ['"Great Vibes"', 'cursive']
            },
            colors: {
                parchment: {
                    50: '#FDFBF7',
                    100: '#F9F5EB',
                    200: '#EFE6D5',
                    300: '#E2D4B7'
                },
                obsidian: {
                    900: '#0B0F17',
                    950: '#06090E'
                }
            }
        }
    }
};
