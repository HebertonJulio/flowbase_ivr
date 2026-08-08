(() => {
  try {
    const savedTheme = localStorage.getItem('flowbase-theme')
      || localStorage.getItem('platform-field-guide-theme');
    const savedSidebarState = localStorage.getItem('flowbase-sidebar-open');
    const preferredTheme = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    const desktopViewport = window.matchMedia('(min-width: 900px)').matches;
    document.documentElement.dataset.theme = savedTheme || preferredTheme;
    document.documentElement.classList.toggle(
      'sidebar-hidden',
      !desktopViewport || savedSidebarState === 'false'
    );
    if (sessionStorage.getItem('flowbase-platform-transition') === 'pending') {
      document.documentElement.classList.add('platform-transition-arriving');
      sessionStorage.removeItem('flowbase-platform-transition');
    }
  } catch {
    document.documentElement.dataset.theme = 'light';
  }
})();
