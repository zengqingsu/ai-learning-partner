export default {
  content: [
    './index.html',
    './src/**/*.{js,ts,jsx,tsx}',
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#4A90E2',
          dark: '#357ABD',
          light: '#5FA3FF',
        },
        secondary: {
          DEFAULT: '#50C878',
          dark: '#3EB564',
          light: '#67DE91',
        },
        accent: {
          DEFAULT: '#FF6B6B',
          dark: '#FF5252',
          light: '#FF8080',
        },
        background: '#F8F9FA',
      },
      fontFamily: {
        sans: ['Roboto', 'Open Sans', 'sans-serif'],
      },
    },
  },
  plugins: [],
};