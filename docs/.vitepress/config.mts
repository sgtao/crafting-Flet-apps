import { defineConfig } from 'vitepress'

// https://vitepress.dev/reference/site-config
export default defineConfig({
  title: "crafting-Flets-apps",
  description: "A VitePress Site",
  themeConfig: {
    // https://vitepress.dev/reference/default-theme-config
    nav: [
      { text: 'Home', link: '/' },
      { text: 'Examples', link: '/0012-markdown-examples' }
    ],

    sidebar: [
      {
        text: 'Examples',
        items: [
          { text: '01-Guide Flet dev', link: '/0308-01-Guide-Start-Flet-dev' },
          { text: '02-Explain-dev-todo-app', link: '/0308-02-Explain-dev-todo-app' },
          { text: 'Markdown Examples', link: '/0012-markdown-examples' },
          { text: 'Runtime API Examples', link: '/0013-api-examples' }
        ]
      }
    ],

    socialLinks: [
      { icon: 'github', link: 'https://github.com/vuejs/vitepress' }
    ]
  }
})
