/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Space Grotesk"', '"IBM Plex Sans"', 'sans-serif'],
      },
      colors: {
        slatebg: '#f2efe8',
        ink: '#1f2a2e',
        accent: '#c24d2c',
        mint: '#1e7a6a',
      },
    },
  },
  plugins: [],
}
