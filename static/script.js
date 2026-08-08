const menuButton = document.querySelector('#menuButton');
const sidebar = document.querySelector('#sidebar');
const sidebarOverlay = document.querySelector('#sidebarOverlay');
const toast = document.querySelector('#toast');
const themeToggle = document.querySelector('#themeToggle');
const headerSearchInput = document.querySelector('#headerSearchInput');
const favoriteButton = document.querySelector('#favoriteButton');
const readingProgress = document.querySelector('#readingProgress');

const platformLinks = document.querySelectorAll('.platform-switcher a');
let platformTransitionStarted = false;
platformLinks.forEach((link) => {
  link.addEventListener('click', (event) => {
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const modifiedClick = event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey;
    if (link.classList.contains('active') || modifiedClick || reducedMotion) return;
    if (platformTransitionStarted) {
      event.preventDefault();
      return;
    }

    event.preventDefault();
    platformTransitionStarted = true;
    try { sessionStorage.setItem('flowbase-platform-transition', 'pending'); } catch { /* Storage can be disabled. */ }
    document.body.classList.add('platform-transition-leaving');
    window.setTimeout(() => { window.location.href = link.href; }, 120);
  });
});

window.setTimeout(() => document.documentElement.classList.remove('platform-transition-arriving'), 220);
window.addEventListener('pageshow', () => {
  platformTransitionStarted = false;
  document.body.classList.remove('platform-transition-leaving');
});

function updateThemeControl() {
  if (!themeToggle) return;
  const isDark = document.documentElement.dataset.theme === 'dark';
  themeToggle.querySelector('.theme-icon').textContent = isDark ? '☀' : '☾';
  themeToggle.setAttribute('aria-label', isDark ? 'Ativar modo claro' : 'Ativar modo escuro');
  themeToggle.setAttribute('title', isDark ? 'Ativar modo claro' : 'Ativar modo escuro');
}

themeToggle?.addEventListener('click', () => {
  const nextTheme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme = nextTheme;
  try { localStorage.setItem('flowbase-theme', nextTheme); } catch { /* Storage can be disabled. */ }
  updateThemeControl();
});
updateThemeControl();

function setMenu(open, persist = true, restoreFocus = false) {
  if (!menuButton || !sidebar || !sidebarOverlay) return;
  const mobile = window.innerWidth < 900;
  menuButton.setAttribute('aria-expanded', String(open));
  menuButton.setAttribute('aria-label', open ? 'Ocultar trilha' : 'Abrir trilha');
  menuButton.setAttribute('title', open ? 'Ocultar trilha' : 'Abrir trilha');
  menuButton.classList.toggle('open', open);
  sidebar.setAttribute('aria-hidden', String(!open));
  sidebar.toggleAttribute('inert', !open);
  document.documentElement.classList.toggle('sidebar-hidden', !open);
  sidebarOverlay.classList.toggle('show', open && mobile);
  document.body.classList.toggle('menu-open', open && mobile);
  if (persist && !mobile) {
    try { localStorage.setItem('flowbase-sidebar-open', String(open)); }
    catch { /* Storage can be disabled. */ }
  }
  if (restoreFocus && !open) menuButton.focus();
}

menuButton?.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') !== 'true';
  setMenu(open, true);
  if (open && window.innerWidth < 900) {
    window.setTimeout(() => {
      (sidebar.querySelector('.active') || sidebar.querySelector('.sidebar-search-link'))?.focus();
    }, 180);
  }
});
sidebarOverlay?.addEventListener('click', () => setMenu(false, false, true));
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && window.innerWidth < 900
      && menuButton?.getAttribute('aria-expanded') === 'true') {
    setMenu(false, false, true);
  }
});

const desktopViewport = window.matchMedia('(min-width: 900px)');
const getDesktopSidebarPreference = () => {
  try { return localStorage.getItem('flowbase-sidebar-open') !== 'false'; }
  catch { /* The default is open when storage is unavailable. */ }
  return true;
};
let sidebarInitiallyOpen = desktopViewport.matches && getDesktopSidebarPreference();
setMenu(sidebarInitiallyOpen, false);
desktopViewport.addEventListener('change', (event) => {
  setMenu(event.matches ? getDesktopSidebarPreference() : false, false);
});

document.addEventListener('keydown', (event) => {
  const target = event.target;
  const isTyping = target instanceof HTMLInputElement
    || target instanceof HTMLTextAreaElement
    || target instanceof HTMLSelectElement
    || target?.isContentEditable;
  const searchShortcut = (event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k';
  const slashShortcut = event.key === '/' && !isTyping && !event.ctrlKey && !event.metaKey;
  if (!searchShortcut && !slashShortcut) return;
  event.preventDefault();
  if (headerSearchInput && headerSearchInput.offsetParent !== null) {
    headerSearchInput.focus();
    headerSearchInput.select();
  } else {
    window.location.assign(document.querySelector('.header-search')?.action || '/buscar');
  }
});

document.querySelectorAll('[data-collapsible-nav]').forEach((section) => {
  const toggle = section.querySelector('.nav-section-toggle');
  const contentId = toggle?.getAttribute('aria-controls');
  const content = contentId ? document.getElementById(contentId) : null;
  if (!toggle || !content) return;

  const storageKey = section.dataset.storageKey;
  let initiallyOpen = false;
  try { initiallyOpen = Boolean(storageKey) && sessionStorage.getItem(storageKey) === 'true'; }
  catch { /* Collapsible navigation starts closed when storage is unavailable. */ }
  if (section.hasAttribute('data-open-when-active') && content.querySelector('.active')) {
    initiallyOpen = true;
  }

  const setSectionOpen = (open) => {
    toggle.setAttribute('aria-expanded', String(open));
    content.hidden = !open;
  };

  setSectionOpen(initiallyOpen);
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    setSectionOpen(open);
    try {
      if (storageKey) sessionStorage.setItem(storageKey, String(open));
    }
    catch { /* Storage can be disabled. */ }
  });
});

function showToast(message) {
  if (!toast) return;
  toast.textContent = message;
  toast.classList.add('show');
  window.clearTimeout(showToast.timeout);
  showToast.timeout = window.setTimeout(() => toast.classList.remove('show'), 2200);
}

const writeToClipboard = async (content) => {
  if (navigator.clipboard?.writeText) {
    await navigator.clipboard.writeText(content);
    return;
  }
  const fallback = document.createElement('textarea');
  fallback.value = content;
  fallback.setAttribute('readonly', '');
  fallback.style.position = 'fixed';
  fallback.style.opacity = '0';
  document.body.append(fallback);
  fallback.select();
  const copied = document.execCommand('copy');
  fallback.remove();
  if (!copied) throw new Error('Clipboard unavailable');
};

document.querySelectorAll('[data-copy]').forEach((button) => {
  button.addEventListener('click', async () => {
    const target = document.getElementById(button.dataset.copy);
    if (!target) return;
    try {
      const content = button.hasAttribute('data-copy-exact') ? target.textContent : target.innerText;
      const originalText = button.textContent;
      await writeToClipboard(content);
      button.textContent = 'Copiado';
      showToast('Código copiado.');
      window.setTimeout(() => { button.textContent = originalText; }, 1800);
    } catch {
      showToast('Não foi possível copiar automaticamente.');
    }
  });
});

const RECENT_PAGES_KEY = 'flowbase-recent-pages-v1';
const FAVORITE_PAGES_KEY = 'flowbase-favorite-pages-v1';
const readLocalList = (key) => {
  try {
    const parsed = JSON.parse(localStorage.getItem(key) || '[]');
    return Array.isArray(parsed) ? parsed.filter((item) => item && typeof item === 'object') : [];
  } catch {
    return [];
  }
};
const writeLocalList = (key, items) => {
  try {
    localStorage.setItem(key, JSON.stringify(items));
    return true;
  } catch {
    return false;
  }
};
const safeLocalUrl = (value) => {
  try {
    const url = new URL(value, window.location.origin);
    if (url.origin !== window.location.origin) return null;
    return `${url.pathname}${url.search}${url.hash}`;
  } catch {
    return null;
  }
};
const getCurrentPageRecord = () => {
  const title = document.querySelector('h1')?.textContent.trim();
  if (!title) return null;
  return {
    title: title.slice(0, 140),
    section: document.body.dataset.platform || 'FlowBase',
    url: `${window.location.pathname}${window.location.search}`,
    visitedAt: Date.now()
  };
};

const currentPageRecord = getCurrentPageRecord();
const endpoint = document.body.dataset.endpoint;
if (currentPageRecord && !['home', 'genesys_home', 'search'].includes(endpoint)) {
  const recentPages = readLocalList(RECENT_PAGES_KEY)
    .filter((item) => safeLocalUrl(item.url) && item.url !== currentPageRecord.url);
  writeLocalList(RECENT_PAGES_KEY, [currentPageRecord, ...recentPages].slice(0, 6));
}

const renderFavoriteButton = () => {
  if (!favoriteButton || !currentPageRecord) return;
  const saved = readLocalList(FAVORITE_PAGES_KEY)
    .some((item) => safeLocalUrl(item.url) === currentPageRecord.url);
  favoriteButton.classList.toggle('saved', saved);
  favoriteButton.setAttribute('aria-pressed', String(saved));
  favoriteButton.setAttribute(
    'aria-label',
    saved ? 'Remover esta página dos favoritos' : 'Salvar esta página nos favoritos'
  );
  favoriteButton.setAttribute('title', saved ? 'Remover dos favoritos' : 'Salvar nos favoritos');
  favoriteButton.querySelector('span').textContent = saved ? '★' : '☆';
};

favoriteButton?.addEventListener('click', () => {
  if (!currentPageRecord) return;
  const favorites = readLocalList(FAVORITE_PAGES_KEY)
    .filter((item) => safeLocalUrl(item.url));
  const alreadySaved = favorites.some((item) => item.url === currentPageRecord.url);
  const nextFavorites = alreadySaved
    ? favorites.filter((item) => item.url !== currentPageRecord.url)
    : [currentPageRecord, ...favorites].slice(0, 20);
  if (!writeLocalList(FAVORITE_PAGES_KEY, nextFavorites)) {
    showToast('Não foi possível salvar o favorito neste navegador.');
    return;
  }
  renderFavoriteButton();
  showToast(alreadySaved ? 'Página removida dos favoritos.' : 'Página salva nos favoritos.');
});
renderFavoriteButton();

const createLocalLibraryItem = (item, removable = false) => {
  const url = safeLocalUrl(item.url);
  if (!url) return null;
  const row = document.createElement('div');
  row.className = 'local-library-item';
  const link = document.createElement('a');
  link.href = url;
  const meta = document.createElement('span');
  meta.textContent = item.section || 'FlowBase';
  const title = document.createElement('strong');
  title.textContent = String(item.title || 'Conteúdo').slice(0, 140);
  link.append(meta, title);
  row.append(link);
  if (removable) {
    const remove = document.createElement('button');
    remove.type = 'button';
    remove.textContent = '×';
    remove.setAttribute('aria-label', `Remover ${title.textContent} dos favoritos`);
    remove.addEventListener('click', () => {
      const next = readLocalList(FAVORITE_PAGES_KEY).filter((saved) => saved.url !== item.url);
      writeLocalList(FAVORITE_PAGES_KEY, next);
      renderLocalLibraries();
    });
    row.append(remove);
  }
  return row;
};

function renderLocalLibraries() {
  const libraries = [
    { selector: '[data-local-list="recent"]', key: RECENT_PAGES_KEY, removable: false, empty: 'As páginas abertas recentemente aparecerão aqui.' },
    { selector: '[data-local-list="favorites"]', key: FAVORITE_PAGES_KEY, removable: true, empty: 'Use a estrela no cabeçalho para salvar páginas importantes.' }
  ];
  libraries.forEach(({ selector, key, removable, empty }) => {
    const container = document.querySelector(selector);
    if (!container) return;
    const maximumItems = removable ? 20 : 6;
    const items = readLocalList(key)
      .filter((item) => safeLocalUrl(item.url))
      .slice(0, maximumItems);
    container.replaceChildren();
    if (!items.length) {
      const message = document.createElement('p');
      message.className = 'local-library-empty';
      message.textContent = empty;
      container.append(message);
      return;
    }
    items.forEach((item) => {
      const row = createLocalLibraryItem(item, removable);
      if (row) container.append(row);
    });
  });
  const clearRecentButton = document.querySelector('[data-clear-recent]');
  if (clearRecentButton) clearRecentButton.hidden = readLocalList(RECENT_PAGES_KEY).length === 0;
}

document.querySelector('[data-clear-recent]')?.addEventListener('click', () => {
  writeLocalList(RECENT_PAGES_KEY, []);
  renderLocalLibraries();
  showToast('Histórico recente limpo.');
});
renderLocalLibraries();

let readingProgressFrame = null;
const renderReadingProgress = () => {
  readingProgressFrame = null;
  if (!readingProgress) return;
  const scrollable = document.documentElement.scrollHeight - window.innerHeight;
  const percentage = scrollable > 0 ? Math.min(100, Math.max(0, (window.scrollY / scrollable) * 100)) : 0;
  readingProgress.style.width = `${percentage}%`;
};
const requestReadingProgress = () => {
  if (readingProgressFrame === null) {
    readingProgressFrame = window.requestAnimationFrame(renderReadingProgress);
  }
};
window.addEventListener('scroll', requestReadingProgress, { passive: true });
window.addEventListener('resize', requestReadingProgress);
renderReadingProgress();

const pageTocLinks = [...document.querySelectorAll(
  '.module-toc a[href^="#"], .doc-aside a[href^="#"], .mobile-page-toc a[href^="#"], .page-jump-nav a[href^="#"]'
)];
if (pageTocLinks.length && 'IntersectionObserver' in window) {
  const sectionLinks = new Map();
  pageTocLinks.forEach((link) => {
    const id = decodeURIComponent(link.hash.slice(1));
    if (!document.getElementById(id)) return;
    if (!sectionLinks.has(id)) sectionLinks.set(id, []);
    sectionLinks.get(id).push(link);
  });
  const setCurrentSection = (id) => {
    pageTocLinks.forEach((link) => {
      const current = decodeURIComponent(link.hash.slice(1)) === id;
      link.classList.toggle('current', current);
      if (current) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
  };
  const observer = new IntersectionObserver((entries) => {
    const visible = entries
      .filter((entry) => entry.isIntersecting)
      .sort((first, second) => first.boundingClientRect.top - second.boundingClientRect.top);
    if (visible[0]) setCurrentSection(visible[0].target.id);
  }, { rootMargin: '-18% 0px -68% 0px', threshold: 0 });
  sectionLinks.forEach((_, id) => observer.observe(document.getElementById(id)));
}
document.querySelectorAll('.mobile-page-toc a').forEach((link) => {
  link.addEventListener('click', () => link.closest('details')?.removeAttribute('open'));
});

const cpfCnpjGeneratorForm = document.querySelector('#cpfCnpjGeneratorForm');
if (cpfCnpjGeneratorForm) {
  const inputVariable = document.querySelector('#documentInputVariable');
  const routingVariable = document.querySelector('#documentRoutingVariable');
  const validationVariable = document.querySelector('#documentValidationVariable');
  const typeVariable = document.querySelector('#documentTypeVariable');
  const typeVariableField = document.querySelector('#documentTypeVariableField');
  const includeDocumentType = document.querySelector('#includeDocumentType');
  const codePreview = document.querySelector('#cpfCnpjCodePreview');
  const payloadPreview = document.querySelector('#cpfCnpjPayloadContent');
  const copyPayloadButton = document.querySelector('#copyCpfCnpjPayload');
  const generatorStatus = document.querySelector('#cpfCnpjGeneratorStatus');
  const identifierPattern = /^[A-Za-z_][A-Za-z0-9_]*(?::[A-Za-z_][A-Za-z0-9_]*)?$/;
  const errorMessage = 'Informe um nome de variável válido.';

  const buildCpfCnpjSnippet = ({
    input,
    routing,
    validation,
    type,
    includeType
  }) => {
    const cpfTypeLine = includeType ? [`\t\tASSIGN ${type} = "cpf"`] : [];
    const cnpjTypeLine = includeType ? [`\t\tASSIGN ${type} = "cnpj"`] : [];

    return [
      '// VALIDAÇÃO DE CPF E CNPJ',
      `IF ${input}.length() == 11 {`,
      '\tASSIGN somaPenultimo = 0',
      '\tASSIGN somaUltimo = 0',
      '\tASSIGN restoPenultimo = 0',
      '\tASSIGN restoUltimo = 0',
      '\tASSIGN cont_vezes = 10',
      '\tFOR i = 1 TO 9 {',
      `\t\tASSIGN somaPenultimo = somaPenultimo + ${input}.mid("{i}",1) * cont_vezes`,
      '\t\tASSIGN cont_vezes = cont_vezes - 1',
      '\t}',
      '\tASSIGN restoPenultimo = 11 - (somaPenultimo % 11)',
      '\tIF restoPenultimo >= 10 { restoPenultimo = 0 }',
      '',
      '\tASSIGN cont_vezes = 11',
      '\tFOR i = 1 TO 10 {',
      `\t\tASSIGN somaUltimo = somaUltimo + ${input}.mid("{i}",1) * cont_vezes`,
      '\t\tASSIGN cont_vezes = cont_vezes - 1',
      '\t}',
      '\tASSIGN restoUltimo = 11 - (somaUltimo % 11)',
      '\tIF restoUltimo >= 10 { restoUltimo = 0 }',
      '',
      `\tIF restoPenultimo == ${input}.mid(10,1) && restoUltimo == ${input}.mid(11,1) {`,
      '\t\tASSIGN cpf_valido = true',
      `\t\tASSIGN ${validation} = true`,
      ...cpfTypeLine,
      `\t\tASSIGN ${routing} = "seguir"`,
      '\t} ELSE {',
      '\t\tASSIGN cpf_valido = false',
      `\t\tASSIGN ${validation} = false`,
      `\t\tASSIGN ${routing} = "rej"`,
      '\t}',
      '\tFOR j = 1 TO 11 {',
      `\t\tIF ${input}.mid(1,1) == ${input}.mid("{j}",1) {`,
      '\t\t\tASSIGN todosIguais_CPF = todosIguais_CPF + 1',
      '\t\t}',
      '\t\tIF todosIguais_CPF == 11 {',
      '\t\t\tASSIGN cpf_valido = false',
      `\t\t\tASSIGN ${validation} = false`,
      `\t\t\tASSIGN ${routing} = "rej"`,
      '\t\t}',
      '\t}',
      '}',
      '',
      `IF ${input}.length() == 14 {`,
      '\tASSIGN somaPenultimo = 0',
      '\tASSIGN somaUltimo = 0',
      '\tASSIGN totalPenultimo = 0',
      '\tASSIGN totalUltimo = 0',
      '',
      '\tASSIGN j = 5',
      '\tFOR i = 1 TO 12 {',
      `\t\tASSIGN posicao = ${input}.mid("{i}",1)`,
      '\t\tASSIGN somaPenultimo = posicao * j',
      `\t\tASSIGN totalPenultimo = totalPenultimo + ${input}.mid("{i}",1) * j`,
      '\t\tj = j - 1',
      '\t\tIF j < 2 { j = 9 }',
      '\t}',
      '\tASSIGN restoPenultimo = 11 - (totalPenultimo % 11)',
      '\tIF restoPenultimo >= 10 { restoPenultimo = 0 }',
      '',
      '\tASSIGN j = 6',
      '\tFOR i = 1 TO 13 {',
      `\t\tASSIGN posicao = ${input}.mid("{i}", 1)`,
      '\t\tASSIGN somaUltimo = posicao * j',
      '\t\tASSIGN totalUltimo = totalUltimo + somaUltimo',
      '\t\tj = j - 1',
      '\t\tIF j < 2 { j = 9 }',
      '\t}',
      '\tASSIGN restoUltimo = 11 - (totalUltimo % 11)',
      '\tIF restoUltimo >= 10 { restoUltimo = 0 }',
      '',
      `\tIF ${input}.mid(13,1) == restoPenultimo && ${input}.mid(14,1) == restoUltimo {`,
      '\t\tASSIGN cnpj_valido = true',
      `\t\tASSIGN ${validation} = true`,
      ...cnpjTypeLine,
      `\t\tASSIGN ${routing} = "seguir"`,
      '\t} ELSE {',
      '\t\tASSIGN cnpj_valido = false',
      `\t\tASSIGN ${validation} = false`,
      `\t\tASSIGN ${routing} = "rej"`,
      '\t}',
      '',
      '\tFOR k = 1 TO 14 {',
      `\t\tIF ${input}.mid(1,1) == ${input}.mid("{k}",1) {`,
      '\t\t\tASSIGN todosIguais_CNPJ = todosIguais_CNPJ + 1',
      '\t\t}',
      '\t\tIF todosIguais_CNPJ == 14 {',
      '\t\t\tASSIGN cnpj_valido = false',
      `\t\t\tASSIGN ${validation} = false`,
      `\t\t\tASSIGN ${routing} = "rej"`,
      '\t\t}',
      '\t}',
      '}'
    ].join('\r\n');
  };

  const buildCpfCnpjPayload = (snippet) => {
    const payload = {
      Actions: [{
        Action: 'SNIPPET',
        ActionID: 1,
        Branches: [],
        BranchesCxs: null,
        Caption: 'Valida CPF/CNPJ',
        Cases: [],
        DefaultNextAction: null,
        DependencyOrder: 0,
        ExtraInfo: {
          Branches: [],
          CaseBranches: [],
          DefaultBranch: { ActionId: -1, KeyName: null, Segments: [] }
        },
        Impl_Type: 0,
        LibraryID: 'b333da63-33c8-4297-a58a-e9546cf7f0f2',
        Parameters: [snippet, 'Limit2K'],
        X: 608,
        Y: 352,
        xws: 0,
        yws: 0
      }],
      BusNo: 0,
      LibraryItem: null,
      MediaType: 0,
      ModifyDate: `/Date(${Date.now()})/`,
      UserID: 0
    };
    const minifiedPayload = JSON.stringify(payload).replace(
      /\/Date\((\d+)\)\//,
      '\\/Date($1)\\/'
    );
    return `INCONTROL.NET-COPYCUTCOMMAND\n${minifiedPayload}`;
  };

  const highlightCpfCnpjSnippet = (snippet) => {
    const tokenPattern = /(\/\/[^\r\n]*|"(?:[^"\\]|\\.)*"|\b(?:IF|ELSE|FOR|TO|ASSIGN|true|false)\b)/g;
    const keywordPattern = /^(?:IF|ELSE|FOR|TO|ASSIGN|true|false)$/;
    const fragment = document.createDocumentFragment();
    snippet.split(tokenPattern).filter(Boolean).forEach((token) => {
      if (!token.startsWith('//') && !token.startsWith('"') && !keywordPattern.test(token)) {
        fragment.append(document.createTextNode(token));
        return;
      }
      const tokenElement = document.createElement('span');
      tokenElement.className = token.startsWith('//')
        ? 'token-comment'
        : token.startsWith('"') ? 'token-string' : 'token-keyword';
      tokenElement.textContent = token;
      fragment.append(tokenElement);
    });
    codePreview.replaceChildren(fragment);
  };

  const validateCpfCnpjInput = (input, required = true) => {
    const valid = !required || identifierPattern.test(input.value.trim());
    input.setAttribute('aria-invalid', String(!valid));
    input.classList.toggle('invalid', !valid);
    input.setCustomValidity(valid ? '' : errorMessage);
    document.querySelector(`#${input.id}Error`).textContent = valid ? '' : errorMessage;
    return valid;
  };

  const renderCpfCnpjGenerator = () => {
    const includeType = includeDocumentType.checked;
    typeVariable.disabled = !includeType;
    typeVariableField.classList.toggle('disabled', !includeType);

    const inputValid = validateCpfCnpjInput(inputVariable);
    const routingValid = validateCpfCnpjInput(routingVariable);
    const validationValid = validateCpfCnpjInput(validationVariable);
    const typeValid = validateCpfCnpjInput(typeVariable, includeType);
    const valid = inputValid && routingValid && validationValid && typeValid;
    copyPayloadButton.disabled = !valid;

    if (!valid) {
      generatorStatus.textContent = 'Corrija os campos destacados para gerar a action.';
      return;
    }

    const snippet = buildCpfCnpjSnippet({
      input: inputVariable.value.trim(),
      routing: routingVariable.value.trim(),
      validation: validationVariable.value.trim(),
      type: typeVariable.value.trim(),
      includeType
    });
    highlightCpfCnpjSnippet(snippet);
    payloadPreview.textContent = buildCpfCnpjPayload(snippet);
    generatorStatus.textContent = includeType
      ? 'Pronto para copiar, incluindo o tipo de documento.'
      : 'Pronto para copiar, sem a variável de tipo de documento.';
  };

  cpfCnpjGeneratorForm.addEventListener('input', renderCpfCnpjGenerator);
  renderCpfCnpjGenerator();
}

const ivrCaseGeneratorForm = document.querySelector('#ivrCaseGeneratorForm');
if (ivrCaseGeneratorForm) {
  const routingModeInputs = Array.from(document.querySelectorAll('input[name="ivrRoutingMode"]'));
  const routingModeNote = document.querySelector('#ivrRoutingModeNote');
  const menuVariableInput = document.querySelector('#ivrMenuVariable');
  const routingVariableInput = document.querySelector('#ivrRoutingVariable');
  const routingVariableField = document.querySelector('#ivrRoutingVariableField');
  const audiosPathInput = document.querySelector('#ivrAudiosPath');
  const scriptsPathInput = document.querySelector('#ivrScriptsPath');
  const environmentInput = document.querySelector('#ivrEnvironment');
  const attemptLimitInput = document.querySelector('#ivrAttemptLimit');
  const exceptionModeInput = document.querySelector('#ivrExceptionMode');
  const rejectionRunsubPathInput = document.querySelector('#ivrRejectionRunsubPath');
  const rejectionRunsubPathField = document.querySelector('#ivrRejectionRunsubPathField');
  const silenceRunsubPathInput = document.querySelector('#ivrSilenceRunsubPath');
  const silenceRunsubPathField = document.querySelector('#ivrSilenceRunsubPathField');
  const scriptPointModeInput = document.querySelector('#ivrScriptPointMode');
  const runsubPathInput = document.querySelector('#ivrRunsubPath');
  const runsubPathField = document.querySelector('#ivrRunsubPathField');
  const emailConfigSection = document.querySelector('#ivrEmailConfigSection');
  const sendSpEmailInput = document.querySelector('#ivrSendSpEmail');
  const emailConfigFields = document.querySelector('#ivrEmailConfigFields');
  const emailConfigNote = document.querySelector('#ivrEmailConfigNote');
  const emailSenderNameInput = document.querySelector('#ivrEmailSenderName');
  const emailSenderUserInput = document.querySelector('#ivrEmailSenderUser');
  const emailRecipientInput = document.querySelector('#ivrEmailRecipient');
  const emailCcInput = document.querySelector('#ivrEmailCc');
  const emailSubjectInput = document.querySelector('#ivrEmailSubject');
  const sectorList = document.querySelector('#ivrSectorList');
  const sectorCount = document.querySelector('#ivrSectorCount');
  const sectorRoutingHint = document.querySelector('#ivrSectorRoutingHint');
  const addSectorButton = document.querySelector('#addIvrSector');
  const codePreview = document.querySelector('#ivrCaseCodePreview');
  const logicPreviewDescription = document.querySelector('#ivrLogicPreviewDescription');
  const payloadPreview = document.querySelector('#ivrCasePayloadContent');
  const subscriptPayloads = document.querySelector('#ivrSubscriptPayloads');
  const rejectionPayloadPreview = document.querySelector('#ivrRejectionPayloadContent');
  const silencePayloadPreview = document.querySelector('#ivrSilencePayloadContent');
  const copyPayloadButton = document.querySelector('#copyIvrCasePayload');
  const copyRejectionPayloadButton = document.querySelector('#copyIvrRejectionPayload');
  const copySilencePayloadButton = document.querySelector('#copyIvrSilencePayload');
  const generatorStatus = document.querySelector('#ivrCaseGeneratorStatus');
  const identifierPattern = /^[A-Za-z_][A-Za-z0-9_]*(?::[A-Za-z_][A-Za-z0-9_]*)?$/;
  const sectorPattern = /^[\p{L}\p{N}][\p{L}\p{N}_ -]*$/u;
  const libraryIds = {
    BEGIN: 'b2f794c5-0232-40e7-9830-76d573bf57d7',
    SNIPPET: 'b333da63-33c8-4297-a58a-e9546cf7f0f2',
    VOICEPARAMS: '7d5d3b99-df55-4ccc-a78a-981b3f99f5be',
    MENU: 'daee9c00-12ce-4222-a42e-307c37d53b7f',
    CASE: '22050500-6dc0-4949-af9c-1e52975f141d',
    IF: '6695ba9c-e1d6-4f3c-a15a-94f1400e3169',
    PLAY: 'b1b9a2dd-65b6-4626-9cf5-9cfa69cf59e2',
    HANGUP: 'b64a6796-4f66-4b1b-a9b5-3af926ab4b7c',
    RETURN: '29864722-5314-434e-9d61-6e2019a0d9fd',
    REQAGENT: '689a4a1b-fa0d-47b3-9a02-cbeb4735f08f',
    RUNSUB: 'f8b958d0-8cd3-40df-97d3-5862930b0807',
    RUNSCRIPT: '93232e99-d607-4e7d-9300-17986d70da3c',
    ONRELEASE: 'ea1363d4-fade-4cac-b15e-c4c514c2f9b5',
    EMAIL: '933f7543-0cd4-4bb3-a403-fbfe14f4d34c'
  };
  const libraryIdPattern = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
  const payloadLibraryIdsAreValid = (payload) => payload.Actions.every((action) =>
    libraryIdPattern.test(action.LibraryID)
  );

  const nextAction = (actionId, text = '') => ({
    ActionID: actionId,
    Index: 0,
    LabelDistance: null,
    Segments: [],
    Text: text
  });

  const extraInfo = ({
    defaultActionId = -1,
    branches = [],
    caseBranches = []
  } = {}) => ({
    Branches: branches,
    CaseBranches: caseBranches,
    DefaultBranch: {
      ActionId: defaultActionId,
      KeyName: null,
      Segments: []
    }
  });

  const createAction = ({
    action,
    id,
    caption,
    parameters,
    x,
    y,
    defaultActionId = null,
    branches = [],
    cases = [],
    extraBranches = [],
    caseBranches = []
  }) => ({
    Action: action,
    ActionID: id,
    Branches: branches,
    BranchesCxs: null,
    Caption: caption,
    Cases: cases,
    DefaultNextAction: defaultActionId === null ? null : nextAction(defaultActionId),
    DependencyOrder: id - 1,
    ExtraInfo: extraInfo({
      defaultActionId: defaultActionId === null ? -1 : defaultActionId,
      branches: extraBranches,
      caseBranches
    }),
    Impl_Type: 0,
    LibraryID: libraryIds[action],
    Parameters: parameters,
    X: x,
    Y: y,
    xws: 0,
    yws: 0
  });

  const buildTreatMenuSnippet = (menuVariable, routingVariable, sectors) => {
    const sectorCases = sectors.flatMap((sector, index) => [
      `\tCASE ${menuVariable} == ${index + 1}{`,
      `\t\tASSIGN ${routingVariable} = "${sector.name}"`,
      '\t}'
    ]);
    return [
      'SELECT{',
      ...sectorCases,
      `\tCASE ${menuVariable}.length() == 0{`,
      `\t\tASSIGN ${routingVariable} = "sil"`,
      '\t\tASSIGN global:tentativas_sil = global:tentativas_sil + 1',
      '\t}',
      '\tDEFAULT{',
      `\t\tASSIGN ${routingVariable} = "rej"`,
      '\t\tASSIGN global:tentativas_rej = global:tentativas_rej + 1',
      '\t}',
      '}'
    ].join('\r\n');
  };

  const buildIvrCoordinates = (sectorCount, usesScriptPoint, routingMode) => {
    const branchGap = 112;
    const minimumBranchY = 48;
    const usesCase = routingMode === 'case';
    const preferredMainY = usesCase ? 368 : 384;
    const branchSpan = Math.max(0, sectorCount - 1) * branchGap;
    const branchStartY = Math.max(minimumBranchY, preferredMainY - (branchSpan / 2));
    const mainY = branchStartY + (branchSpan / 2);
    return {
      mainY,
      branchYs: Array.from({ length: sectorCount }, (_, index) =>
        branchStartY + (index * branchGap)
      ),
      beginX: usesCase ? 48 : 528,
      setVarsX: usesCase ? 144 : 624,
      voiceParamsX: usesCase ? 256 : 736,
      menuX: usesCase ? 368 : 848,
      treatMenuX: 480,
      caseX: 608,
      scriptPointX: usesCase ? 800 : 1280,
      destinationX: usesCase
        ? (usesScriptPoint ? 960 : 800)
        : (usesScriptPoint ? 1440 : 1280),
      exceptionCounterX: 592,
      exceptionX: usesCase ? 480 : 720,
      rejectionMessageX: usesCase ? 368 : 848,
      rejectionRowY: mainY - 128,
      rejectionFinalY: mainY - 240,
      rejectionHangupY: mainY - 320,
      silenceMessageX: usesCase ? 368 : 848,
      silenceRowY: mainY + (usesCase ? 112 : 144),
      silenceFinalY: mainY + (usesCase ? 208 : 240),
      silenceHangupY: mainY + (usesCase ? 304 : 336),
      onReleaseX: 80,
      emailX: 208
    };
  };

  const buildIvrCasePayload = ({
    menuVariable,
    routingVariable,
    audiosPath,
    scriptsPath,
    environment,
    attemptLimit,
    exceptionMode,
    rejectionRunsubPath,
    silenceRunsubPath,
    routingMode,
    scriptPointMode,
    runsubPath,
    sendSpEmail,
    emailSenderName,
    emailSenderAddress,
    emailRecipient,
    emailCc,
    emailSubject,
    sectors
  }) => {
    const actions = [];
    const usesCase = routingMode === 'case';
    const menuActionId = 4;
    const treatMenuActionId = usesCase ? 5 : null;
    const caseActionId = usesCase ? 6 : null;
    const layout = buildIvrCoordinates(
      sectors.length,
      scriptPointMode !== 'none',
      routingMode
    );
    const setVarsCode = [
      `ASSIGN global:audiosPath = "${audiosPath}"\t// caminho onde estao armazenados os audios .wav`,
      `ASSIGN global:caminho = "${scriptsPath}"\t// caminho da pasta de scripts`,
      'ASSIGN global:inicioChamada = now',
      'ASSIGN global:inicioChamadaFormatada = "{datefmt(global:inicioChamada, \'dd/MM/yyyy HH:mm:ss\')}"',
      `ASSIGN ambiente = "${environment}" // DEV ou PRD`,
      '',
      'ASSIGN global:tentativas_rej = 0',
      'ASSIGN global:tentativas_sil = 0',
      'ASSIGN global:lista_sp = ""'
    ].join('\r\n');
    const treatMenuCode = buildTreatMenuSnippet(menuVariable, routingVariable, sectors);
    const prompt = sectors
      .map((sector, index) => `Para ${sector.name}, digite ${index + 1}.`)
      .join(' ');

    let nextId = usesCase ? 7 : 5;
    const sectorRoutes = sectors.map((sector, index) => {
      const scriptPointId = scriptPointMode === 'none' ? null : nextId++;
      const destinationId = nextId++;
      return { ...sector, index, scriptPointId, destinationId };
    });
    let rejectionCounterId;
    let silenceCounterId;
    if (!usesCase) {
      rejectionCounterId = nextId++;
      silenceCounterId = nextId++;
    }
    let rejectionIfId;
    let rejectionMessageId;
    let rejectionFinalId;
    let rejectionHangupId;
    let silenceIfId;
    let silenceMessageId;
    let silenceFinalId;
    let silenceHangupId;
    let rejectionRunsubId;
    let silenceRunsubId;
    if (exceptionMode === 'runsub') {
      rejectionRunsubId = nextId++;
      silenceRunsubId = nextId++;
    } else {
      rejectionIfId = nextId++;
      rejectionMessageId = nextId++;
      rejectionFinalId = nextId++;
      rejectionHangupId = nextId++;
      silenceIfId = nextId++;
      silenceMessageId = nextId++;
      silenceFinalId = nextId++;
      silenceHangupId = nextId++;
    }
    let emailActionId;
    let onReleaseActionId;
    if (sendSpEmail) {
      emailActionId = nextId++;
      onReleaseActionId = nextId++;
    }
    const rejectionTargetId = exceptionMode === 'runsub' ? rejectionRunsubId : rejectionIfId;
    const silenceTargetId = exceptionMode === 'runsub' ? silenceRunsubId : silenceIfId;
    const routeTarget = (route) => route.scriptPointId || route.destinationId;

    const menuCases = sectorRoutes.map((route) => ({
      ActionID: routeTarget(route),
      Index: 0,
      LabelDistance: null,
      Segments: [],
      Text: String(route.index + 1)
    }));
    const menuCaseBranches = sectorRoutes.map((route) => ({
      ActionId: routeTarget(route),
      KeyName: String(route.index + 1),
      Segments: []
    }));
    const timeoutBranch = {
      ActionID: silenceCounterId,
      Index: 2,
      LabelDistance: null,
      Segments: [],
      Text: 'Timeout'
    };

    actions.push(
      createAction({
        action: 'BEGIN',
        id: 1,
        caption: 'Begin',
        parameters: ['', '', ''],
        x: layout.beginX,
        y: layout.mainY,
        defaultActionId: 2
      }),
      createAction({
        action: 'SNIPPET',
        id: 2,
        caption: 'setVars',
        parameters: [setVarsCode, 'Limit2K'],
        x: layout.setVarsX,
        y: layout.mainY,
        defaultActionId: 3
      }),
      createAction({
        action: 'VOICEPARAMS',
        id: 3,
        caption: 'Voiceparams',
        parameters: [
          '70', '0', '23: Marcia, Female (Brazilian Portuguese)', '',
          'NoChange', 'NoChange', 'PhraseList', '', '', '_ASRUniversal', 'NoChange'
        ],
        x: layout.voiceParamsX,
        y: layout.mainY,
        defaultActionId: menuActionId
      }),
      createAction({
        action: 'MENU',
        id: menuActionId,
        caption: 'Menu',
        parameters: [`"%${prompt}"`, '', 'True', '1', '#-', '5', '5', menuVariable],
        x: layout.menuX,
        y: layout.mainY,
        defaultActionId: usesCase ? treatMenuActionId : rejectionCounterId,
        branches: usesCase ? [] : [timeoutBranch],
        cases: usesCase ? [] : menuCases,
        extraBranches: usesCase
          ? []
          : [{ ActionId: silenceCounterId, KeyName: '2', Segments: [] }],
        caseBranches: usesCase ? [] : menuCaseBranches
      })
    );

    if (usesCase) {
      actions.push(
        createAction({
          action: 'SNIPPET',
          id: treatMenuActionId,
          caption: 'Trata Menu',
          parameters: [treatMenuCode, 'Limit2K'],
          x: layout.treatMenuX,
          y: layout.mainY,
          defaultActionId: caseActionId
        })
      );
      const caseRoutes = [
        ...sectorRoutes.map((route) => ({
          ActionID: routeTarget(route),
          Index: 0,
          LabelDistance: null,
          Segments: [],
          Text: route.name
        })),
        {
          ActionID: rejectionTargetId,
          Index: 0,
          LabelDistance: null,
          Segments: [],
          Text: 'rej'
        },
        {
          ActionID: silenceTargetId,
          Index: 0,
          LabelDistance: null,
          Segments: [],
          Text: 'sil'
        }
      ];
      const caseBranchRoutes = [
        ...sectorRoutes.map((route) => ({
          ActionId: routeTarget(route),
          KeyName: route.name,
          Segments: []
        })),
        { ActionId: rejectionTargetId, KeyName: 'rej', Segments: [] },
        { ActionId: silenceTargetId, KeyName: 'sil', Segments: [] }
      ];
      actions.push(createAction({
        action: 'CASE',
        id: caseActionId,
        caption: 'Case Destino',
        parameters: [routingVariable],
        x: layout.caseX,
        y: layout.mainY,
        cases: caseRoutes,
        caseBranches: caseBranchRoutes
      }));
    } else {
      actions.push(
        createAction({
          action: 'SNIPPET',
          id: rejectionCounterId,
          caption: 'add tentativa rej',
          parameters: [
            'ASSIGN global:tentativas_rej = global:tentativas_rej + 1',
            'Limit2K'
          ],
          x: layout.exceptionCounterX,
          y: layout.rejectionRowY,
          defaultActionId: rejectionTargetId
        }),
        createAction({
          action: 'SNIPPET',
          id: silenceCounterId,
          caption: 'add tentativa sil',
          parameters: [
            'ASSIGN global:tentativas_sil = global:tentativas_sil + 1',
            'Limit2K'
          ],
          x: layout.exceptionCounterX,
          y: layout.silenceRowY,
          defaultActionId: silenceTargetId
        })
      );
    }

    sectorRoutes.forEach((route) => {
      const rowY = layout.branchYs[route.index];
      const scriptPointName = `SP${String(route.index + 1).padStart(3, '0')}`;
      if (route.scriptPointId) {
        const scriptPointParameters = scriptPointMode === 'runsub'
          ? [runsubPath, '', 'RTN']
          : [`global:lista_sp.append("${scriptPointName}|")`, 'Limit2K'];
        actions.push(createAction({
          action: scriptPointMode === 'runsub' ? 'RUNSUB' : 'SNIPPET',
          id: route.scriptPointId,
          caption: scriptPointName,
          parameters: scriptPointParameters,
          x: layout.scriptPointX,
          y: rowY,
          defaultActionId: route.destinationId
        }));
      }

      if (route.destination === 'reqagent') {
        actions.push(createAction({
          action: 'REQAGENT',
          id: route.destinationId,
          caption: route.name,
          parameters: [
            route.name, '', 'DefaultfromSkill', '0', '1', '', '1000', '',
            'AfterSequence', 'DefaultFromSkill', '', '1', '20', 'NotApplicable'
          ],
          x: layout.destinationX,
          y: rowY
        }));
      } else if (route.destination === 'runscript') {
        actions.push(createAction({
          action: 'RUNSCRIPT',
          id: route.destinationId,
          caption: route.name,
          parameters: [route.path],
          x: layout.destinationX,
          y: rowY
        }));
      } else if (route.destination === 'runsub') {
        actions.push(createAction({
          action: 'RUNSUB',
          id: route.destinationId,
          caption: route.name,
          parameters: [route.path, '', 'RTN'],
          x: layout.destinationX,
          y: rowY
        }));
      } else {
        actions.push(createAction({
          action: 'PLAY',
          id: route.destinationId,
          caption: route.name,
          parameters: [`"%Você escolheu o setor ${route.name}."`, '', 'True', 'True', '', '', '', ''],
          x: layout.destinationX,
          y: rowY
        }));
      }
    });

    if (exceptionMode === 'runsub') {
      actions.push(
        createAction({
          action: 'RUNSUB',
          id: rejectionRunsubId,
          caption: 'Runsub REJ',
          parameters: [rejectionRunsubPath, '', 'RTN'],
          x: layout.exceptionX,
          y: usesCase ? layout.mainY - 160 : layout.rejectionRowY,
          defaultActionId: menuActionId
        }),
        createAction({
          action: 'RUNSUB',
          id: silenceRunsubId,
          caption: 'Runsub SIL',
          parameters: [silenceRunsubPath, '', 'RTN'],
          x: layout.exceptionX,
          y: usesCase ? layout.mainY + 144 : layout.silenceRowY,
          defaultActionId: menuActionId
        })
      );
    } else {
      const ifBranches = (trueActionId, falseActionId) => [
        {
          ActionID: trueActionId,
          Index: 0,
          LabelDistance: null,
          Segments: [],
          Text: 'True'
        },
        {
          ActionID: falseActionId,
          Index: 1,
          LabelDistance: null,
          Segments: [],
          Text: 'False'
        }
      ];
      const ifExtraBranches = (trueActionId, falseActionId) => [
        { ActionId: trueActionId, KeyName: '0', Segments: [] },
        { ActionId: falseActionId, KeyName: '1', Segments: [] }
      ];
      const finalizationMessage = '"%Limite de tentativas atingido. A ligação será encerrada."';

      actions.push(
        createAction({
          action: 'IF',
          id: rejectionIfId,
          caption: 'maxREJ',
          parameters: [`global:tentativas_rej > ${attemptLimit}`],
          x: layout.exceptionX,
          y: layout.rejectionRowY,
          branches: ifBranches(rejectionFinalId, rejectionMessageId),
          extraBranches: ifExtraBranches(rejectionFinalId, rejectionMessageId)
        }),
        createAction({
          action: 'PLAY',
          id: rejectionMessageId,
          caption: 'Mensagem REJ',
          parameters: ['"%Opção inválida, vamos tentar novamente."', '', 'True', 'True', '', '', '', ''],
          x: layout.rejectionMessageX,
          y: layout.rejectionRowY,
          defaultActionId: menuActionId
        }),
        createAction({
          action: 'PLAY',
          id: rejectionFinalId,
          caption: 'Finalização REJ',
          parameters: [finalizationMessage, '', 'True', 'True', '', '', '', ''],
          x: layout.exceptionX,
          y: layout.rejectionFinalY,
          defaultActionId: rejectionHangupId
        }),
        createAction({
          action: 'HANGUP',
          id: rejectionHangupId,
          caption: 'Hangup',
          parameters: [],
          x: layout.exceptionX,
          y: layout.rejectionHangupY
        }),
        createAction({
          action: 'IF',
          id: silenceIfId,
          caption: 'maxSIL',
          parameters: [`global:tentativas_sil > ${attemptLimit}`],
          x: layout.exceptionX,
          y: layout.silenceRowY,
          branches: ifBranches(silenceFinalId, silenceMessageId),
          extraBranches: ifExtraBranches(silenceFinalId, silenceMessageId)
        }),
        createAction({
          action: 'PLAY',
          id: silenceMessageId,
          caption: 'Mensagem SIL',
          parameters: ['"%Olá, você ainda está aí?"', '', 'True', 'True', '', '', '', ''],
          x: layout.silenceMessageX,
          y: layout.silenceRowY,
          defaultActionId: menuActionId
        }),
        createAction({
          action: 'PLAY',
          id: silenceFinalId,
          caption: 'Finalização SIL',
          parameters: [finalizationMessage, '', 'True', 'True', '', '', '', ''],
          x: layout.exceptionX,
          y: layout.silenceFinalY,
          defaultActionId: silenceHangupId
        }),
        createAction({
          action: 'HANGUP',
          id: silenceHangupId,
          caption: 'Hangup',
          parameters: [],
          x: layout.exceptionX,
          y: layout.silenceHangupY
        })
      );
    }

    if (sendSpEmail) {
      const lowestRouteY = layout.branchYs.at(-1) || layout.mainY;
      const releaseY = Math.max(lowestRouteY, layout.silenceHangupY) + 128;
      actions.push(
        createAction({
          action: 'EMAIL',
          id: emailActionId,
          caption: 'Email',
          parameters: [
            'Automatic',
            emailSenderName,
            emailSenderAddress,
            '',
            emailRecipient,
            emailCc,
            emailSubject,
            '"Horário da chamada: {inicioChamadaFormatada} | Script Points: {lista_sp}"',
            '',
            '',
            'ERRMSG'
          ],
          x: layout.emailX,
          y: releaseY
        }),
        createAction({
          action: 'ONRELEASE',
          id: onReleaseActionId,
          caption: 'Onrelease',
          parameters: ['', ''],
          x: layout.onReleaseX,
          y: releaseY,
          defaultActionId: emailActionId
        })
      );
    }

    const payload = {
      Actions: actions.sort((first, second) => first.ActionID - second.ActionID),
      BusNo: 0,
      LibraryItem: null,
      MediaType: 0,
      ModifyDate: `/Date(${Date.now()})/`,
      UserID: 0
    };
    return { payload, setVarsCode, treatMenuCode };
  };

  const buildExceptionSubscriptPayload = (kind, attemptLimit) => {
    const isRejection = kind === 'rej';
    const counter = isRejection ? 'global:tentativas_rej' : 'global:tentativas_sil';
    const retryCaption = isRejection ? 'Play REJ' : 'Play SIL';
    const retryAudio = isRejection ? 'invalido.wav' : 'silencio.wav';
    const finalAudio = isRejection ? 'finaliza_invalido.wav' : 'finaliza_silencio.wav';
    const trueBranch = {
      ActionID: 3,
      Index: 0,
      LabelDistance: null,
      Segments: [],
      Text: 'True'
    };
    const falseBranch = {
      ActionID: 5,
      Index: 1,
      LabelDistance: null,
      Segments: [],
      Text: 'False'
    };
    const actions = [
      createAction({
        action: 'BEGIN',
        id: 1,
        caption: 'Begin',
        parameters: ['', '', ''],
        x: 112,
        y: 240,
        defaultActionId: 2
      }),
      createAction({
        action: 'IF',
        id: 2,
        caption: 'Verifica Tentativas',
        parameters: [`${counter} > ${attemptLimit}`],
        x: 256,
        y: 240,
        branches: [trueBranch, falseBranch],
        extraBranches: [
          { ActionId: 3, KeyName: '0', Segments: [] },
          { ActionId: 5, KeyName: '1', Segments: [] }
        ]
      }),
      createAction({
        action: 'PLAY',
        id: 3,
        caption: 'Finaliza',
        parameters: [`"{global:audiosPath}${finalAudio}"`, '', 'True', 'True', '', '', '', ''],
        x: 256,
        y: 384,
        defaultActionId: 4
      }),
      createAction({
        action: 'HANGUP',
        id: 4,
        caption: 'Hangup',
        parameters: [],
        x: 256,
        y: 480
      }),
      createAction({
        action: 'PLAY',
        id: 5,
        caption: retryCaption,
        parameters: [`"{global:audiosPath}${retryAudio}"`, '', 'True', 'True', '', '', '', ''],
        x: 400,
        y: 240,
        defaultActionId: 6
      }),
      createAction({
        action: 'RETURN',
        id: 6,
        caption: 'Retorna ao Script Principal',
        parameters: [''],
        x: 512,
        y: 240
      })
    ];
    return {
      Actions: actions,
      BusNo: 0,
      LibraryItem: null,
      MediaType: 0,
      ModifyDate: `/Date(${Date.now()})/`,
      UserID: 0
    };
  };

  const formatStudioCopyPayload = (payload) => {
    const minifiedPayload = JSON.stringify(payload).replace(
      /\/Date\((\d+)\)\//,
      '\\/Date($1)\\/'
    );
    return `INCONTROL.NET-COPYCUTCOMMAND\n${minifiedPayload}`;
  };

  const validateDirectMenuLayout = (payload) => {
    const menuAction = payload.Actions.find((action) => action.Action === 'MENU');
    if (!menuAction || menuAction.Cases.length === 0) return false;
    const actionById = new Map(payload.Actions.map((action) => [action.ActionID, action]));
    const routeTargets = menuAction.Cases
      .map((route) => actionById.get(route.ActionID))
      .filter(Boolean);
    if (routeTargets.length !== menuAction.Cases.length) return false;

    const firstRouteX = Math.min(...routeTargets.map((action) => action.X));
    const routeYs = routeTargets.map((action) => action.Y).sort((first, second) => first - second);
    const routesKeepVerticalGrid = routeYs.every((y, index) =>
      index === 0 || y - routeYs[index - 1] === 112
    );
    const corridorIsClear = payload.Actions.every((action) =>
      action.X <= menuAction.X || action.X >= firstRouteX
    );
    const rejectionCounter = actionById.get(menuAction.DefaultNextAction?.ActionID);
    const timeoutBranch = menuAction.Branches.find((branch) => branch.Text === 'Timeout');
    const silenceCounter = actionById.get(timeoutBranch?.ActionID);
    const exceptionsStayLeft = rejectionCounter?.X < menuAction.X
      && silenceCounter?.X < menuAction.X;
    const occupiedCoordinates = new Set(
      payload.Actions.map((action) => `${action.X},${action.Y}`)
    );

    return firstRouteX > menuAction.X
      && routesKeepVerticalGrid
      && corridorIsClear
      && exceptionsStayLeft
      && occupiedCoordinates.size === payload.Actions.length;
  };

  const validateGeneratedPayload = (
    payload,
    routingVariable,
    exceptionMode,
    routingMode,
    sendSpEmail
  ) => {
    const actionIds = new Set(payload.Actions.map((action) => action.ActionID));
    if (actionIds.size !== payload.Actions.length) return false;
    const referencedIds = [];
    payload.Actions.forEach((action) => {
      if (action.DefaultNextAction) referencedIds.push(action.DefaultNextAction.ActionID);
      action.Branches.forEach((branch) => referencedIds.push(branch.ActionID));
      action.Cases.forEach((branch) => referencedIds.push(branch.ActionID));
      const matchingCaseKeys = action.Cases.every((branch) =>
        action.ExtraInfo.CaseBranches.some((extraBranch) =>
          extraBranch.ActionId === branch.ActionID && extraBranch.KeyName === branch.Text
        )
      );
      if (!matchingCaseKeys) referencedIds.push(Number.NaN);
    });
    const caseAction = payload.Actions.find((action) => action.Action === 'CASE');
    const actionById = new Map(payload.Actions.map((action) => [action.ActionID, action]));
    const ifActions = payload.Actions.filter((action) => action.Action === 'IF');
    const validIfActions = ifActions.length === 2 && ifActions.every((action) => {
      const trueBranch = action.Branches.find((branch) => branch.Text === 'True');
      const falseBranch = action.Branches.find((branch) => branch.Text === 'False');
      return action.Parameters.length === 1
        && action.DefaultNextAction === null
        && action.Branches.length === 2
        && Boolean(trueBranch)
        && trueBranch.Index === 0
        && Boolean(falseBranch)
        && falseBranch.Index === 1
        && action.ExtraInfo.Branches.some((branch) =>
          branch.ActionId === trueBranch.ActionID && branch.KeyName === '0'
        )
        && action.ExtraInfo.Branches.some((branch) =>
          branch.ActionId === falseBranch.ActionID && branch.KeyName === '1'
        );
    });
    const rejectionCase = caseAction?.Cases.find((branch) => branch.Text === 'rej');
    const silenceCase = caseAction?.Cases.find((branch) => branch.Text === 'sil');
    const menuAction = payload.Actions.find((action) => action.Action === 'MENU');
    const usesCase = routingMode === 'case';
    const rejectionCounter = usesCase
      ? null
      : actionById.get(menuAction?.DefaultNextAction?.ActionID);
    const timeoutBranch = menuAction?.Branches.find((branch) => branch.Text === 'Timeout');
    const silenceCounter = usesCase ? null : actionById.get(timeoutBranch?.ActionID);
    const rejectionTarget = usesCase
      ? actionById.get(rejectionCase?.ActionID)
      : actionById.get(rejectionCounter?.DefaultNextAction?.ActionID);
    const silenceTarget = usesCase
      ? actionById.get(silenceCase?.ActionID)
      : actionById.get(silenceCounter?.DefaultNextAction?.ActionID);
    const validRouting = usesCase
      ? Boolean(caseAction)
        && caseAction.Parameters.length === 1
        && caseAction.Parameters[0] === routingVariable
        && menuAction?.Cases.length === 0
      : !caseAction
        && menuAction?.Cases.length > 0
        && menuAction.Cases.every((branch, index) => branch.Text === String(index + 1))
        && timeoutBranch?.Index === 2
        && menuAction.ExtraInfo.Branches.some((branch) =>
          branch.ActionId === timeoutBranch.ActionID && branch.KeyName === '2'
        )
        && rejectionCounter?.Action === 'SNIPPET'
        && rejectionCounter.Caption === 'add tentativa rej'
        && rejectionCounter.Parameters[0].includes('global:tentativas_rej + 1')
        && silenceCounter?.Action === 'SNIPPET'
        && silenceCounter.Caption === 'add tentativa sil'
        && silenceCounter.Parameters[0].includes('global:tentativas_sil + 1')
        && validateDirectMenuLayout(payload);
    const validExceptionRoutes = exceptionMode === 'runsub'
      ? ifActions.length === 0
        && rejectionTarget?.Action === 'RUNSUB'
        && rejectionTarget.Caption === 'Runsub REJ'
        && rejectionTarget.Parameters.length === 3
        && rejectionTarget.DefaultNextAction?.ActionID === menuAction?.ActionID
        && silenceTarget?.Action === 'RUNSUB'
        && silenceTarget.Caption === 'Runsub SIL'
        && silenceTarget.Parameters.length === 3
        && silenceTarget.DefaultNextAction?.ActionID === menuAction?.ActionID
      : validIfActions
        && rejectionTarget?.Caption === 'maxREJ'
        && silenceTarget?.Caption === 'maxSIL';
    const onReleaseAction = payload.Actions.find((action) => action.Action === 'ONRELEASE');
    const emailAction = payload.Actions.find((action) => action.Action === 'EMAIL');
    const validEmailEvent = sendSpEmail
      ? onReleaseAction?.Parameters.length === 2
        && onReleaseAction.DefaultNextAction?.ActionID === emailAction?.ActionID
        && !referencedIds.includes(onReleaseAction.ActionID)
        && emailAction?.Parameters.length === 11
        && emailAction.Parameters[0] === 'Automatic'
        && emailAction.Parameters[1].length > 0
        && emailAction.Parameters[2].endsWith('@niceincontact.com')
        && emailAction.Parameters[4].length > 0
        && emailAction.Parameters[6].length > 0
        && emailAction.Parameters[7]
          === '"Horário da chamada: {inicioChamadaFormatada} | Script Points: {lista_sp}"'
        && emailAction.Parameters[10] === 'ERRMSG'
        && emailAction.DefaultNextAction === null
        && onReleaseAction.Y === emailAction.Y
        && onReleaseAction.X < emailAction.X
      : !onReleaseAction && !emailAction;
    return referencedIds.every((id) => actionIds.has(id))
      && payloadLibraryIdsAreValid(payload)
      && validRouting
      && validExceptionRoutes
      && validEmailEvent;
  };

  const validateExceptionSubscriptPayload = (payload, counter, attemptLimit) => {
    const actions = payload.Actions;
    const actionById = new Map(actions.map((action) => [action.ActionID, action]));
    if (actions.length !== 6 || actionById.size !== actions.length) return false;
    const references = [];
    actions.forEach((action) => {
      if (action.DefaultNextAction) references.push(action.DefaultNextAction.ActionID);
      action.Branches.forEach((branch) => references.push(branch.ActionID));
    });
    const ifAction = actions.find((action) => action.Action === 'IF');
    const trueBranch = ifAction?.Branches.find((branch) => branch.Text === 'True');
    const falseBranch = ifAction?.Branches.find((branch) => branch.Text === 'False');
    const finalPlay = actionById.get(trueBranch?.ActionID);
    const retryPlay = actionById.get(falseBranch?.ActionID);
    return payloadLibraryIdsAreValid(payload)
      && references.every((id) => actionById.has(id))
      && ifAction?.Parameters[0] === `${counter} > ${attemptLimit}`
      && trueBranch?.Index === 0
      && falseBranch?.Index === 1
      && ifAction.ExtraInfo.Branches.some((branch) =>
        branch.ActionId === trueBranch.ActionID && branch.KeyName === '0'
      )
      && ifAction.ExtraInfo.Branches.some((branch) =>
        branch.ActionId === falseBranch.ActionID && branch.KeyName === '1'
      )
      && finalPlay?.Caption === 'Finaliza'
      && actionById.get(finalPlay.DefaultNextAction?.ActionID)?.Action === 'HANGUP'
      && retryPlay?.Action === 'PLAY'
      && actionById.get(retryPlay.DefaultNextAction?.ActionID)?.Action === 'RETURN';
  };

  const highlightIvrSnippet = (snippet) => {
    const tokenPattern = /(\/\/[^\r\n]*|"(?:[^"\\]|\\.)*"|\b(?:SELECT|CASE|DEFAULT|ASSIGN|IF|MENU|PLAY|REQAGENT|RUNSCRIPT|RUNSUB|RETURN|SNIPPET|VOICEPARAMS|HANGUP|ONRELEASE|EMAIL|True|False)\b)/g;
    const keywordPattern = /^(?:SELECT|CASE|DEFAULT|ASSIGN|IF|MENU|PLAY|REQAGENT|RUNSCRIPT|RUNSUB|RETURN|SNIPPET|VOICEPARAMS|HANGUP|ONRELEASE|EMAIL|True|False)$/;
    const fragment = document.createDocumentFragment();
    snippet.split(tokenPattern).filter(Boolean).forEach((token) => {
      if (!token.startsWith('//') && !token.startsWith('"') && !keywordPattern.test(token)) {
        fragment.append(document.createTextNode(token));
        return;
      }
      const tokenElement = document.createElement('span');
      tokenElement.className = token.startsWith('//')
        ? 'token-comment'
        : token.startsWith('"') ? 'token-string' : 'token-keyword';
      tokenElement.textContent = token;
      fragment.append(tokenElement);
    });
    codePreview.replaceChildren(fragment);
  };

  const validateVariable = (input) => {
    const valid = identifierPattern.test(input.value.trim());
    const message = valid ? '' : 'Informe um nome de variável válido.';
    input.classList.toggle('invalid', !valid);
    input.setAttribute('aria-invalid', String(!valid));
    input.setCustomValidity(message);
    document.querySelector(`#${input.id}Error`).textContent = message;
    return valid;
  };

  const getSectors = () => Array.from(sectorList.querySelectorAll('[data-sector-row]')).map((row) => ({
    row,
    input: row.querySelector('[data-sector-name]'),
    destinationInput: row.querySelector('[data-sector-destination]'),
    pathInput: row.querySelector('[data-sector-path]'),
    pathField: row.querySelector('[data-sector-path-field]'),
    pathError: row.querySelector('[data-sector-path-error]'),
    error: row.querySelector('[data-sector-error]')
  }));

  const updateSectorRows = () => {
    const sectors = getSectors();
    sectors.forEach((sector, index) => {
      sector.row.querySelector('label span').textContent = `Opção ${index + 1}`;
      const name = sector.input.value.trim() || `opção ${index + 1}`;
      sector.row.querySelector('[data-remove-sector]').setAttribute('aria-label', `Remover ${name}`);
      const usesScriptDestination = ['runscript', 'runsub'].includes(
        sector.destinationInput.value
      );
      sector.pathField.hidden = !usesScriptDestination;
      sector.pathInput.disabled = !usesScriptDestination;
      sector.pathField.querySelector('span').textContent = usesScriptDestination
        ? `Caminho do ${sector.destinationInput.value.toUpperCase()}`
        : 'Caminho do script';
    });
    addSectorButton.disabled = sectors.length >= 9;
    sectorCount.textContent = `${sectors.length} ${sectors.length === 1 ? 'opção' : 'opções'}`;
    sectorList.classList.toggle('single-sector', sectors.length === 1);
  };

  const validateSectors = () => {
    const sectors = getSectors();
    const normalizedNames = sectors.map((sector) => sector.input.value.trim().toLocaleLowerCase('pt-BR'));
    const directPathPattern = /^~\\[^"\r\n]*$/;
    const variablePathPattern = /^\{[A-Za-z_][A-Za-z0-9_]*(?::[A-Za-z_][A-Za-z0-9_]*)?\}[^"\r\n]*$/;
    let allValid = sectors.length >= 1 && sectors.length <= 9;
    return {
      valid: sectors.reduce((validSoFar, sector, index) => {
        const name = sector.input.value.trim();
        const unique = normalizedNames.indexOf(normalizedNames[index]) === index;
        const validName = name.length <= 40 && sectorPattern.test(name) && unique
          && name !== 'sil' && name !== 'rej';
        const message = validName
          ? ''
          : !unique ? 'Use um nome único.'
            : name === 'sil' || name === 'rej' ? '“sil” e “rej” são rotas reservadas.'
              : 'Use até 40 caracteres: letras, números, espaço, hífen ou underscore.';
        sector.input.classList.toggle('invalid', !validName);
        sector.input.setAttribute('aria-invalid', String(!validName));
        sector.input.setCustomValidity(message);
        sector.error.textContent = message;
        const usesScriptDestination = ['runscript', 'runsub'].includes(
          sector.destinationInput.value
        );
        const path = sector.pathInput.value.trim();
        const validPath = !usesScriptDestination
          || directPathPattern.test(path)
          || variablePathPattern.test(path);
        const pathMessage = validPath
          ? ''
          : 'Use ~\\pasta\\script ou uma variável como {global:caminho}Script_destino.';
        sector.pathInput.classList.toggle('invalid', !validPath);
        sector.pathInput.setAttribute('aria-invalid', String(!validPath));
        sector.pathInput.setCustomValidity(pathMessage);
        sector.pathError.textContent = pathMessage;
        allValid = allValid && validName && validPath;
        return validSoFar && validName && validPath;
      }, allValid),
      sectors: sectors.map((sector) => ({
        name: sector.input.value.trim(),
        destination: sector.destinationInput.value,
        path: sector.pathInput.value.trim()
      }))
    };
  };

  const validateRunsubPath = (input, required, errorElementId, example) => {
    const value = input.value.trim();
    const directPathPattern = /^~\\[^"\r\n]*$/;
    const variablePathPattern = /^\{[A-Za-z_][A-Za-z0-9_]*(?::[A-Za-z_][A-Za-z0-9_]*)?\}[^"\r\n]*$/;
    const valid = !required || directPathPattern.test(value) || variablePathPattern.test(value);
    const message = valid
      ? ''
      : `Use ~\\pasta\\script ou uma variável como ${example}.`;
    input.classList.toggle('invalid', !valid);
    input.setAttribute('aria-invalid', String(!valid));
    input.setCustomValidity(message);
    document.querySelector(`#${errorElementId}`).textContent = message;
    return valid;
  };

  const validatePathValue = (input) => {
    const value = input.value.trim();
    const valid = value.length <= 500 && !/["\r\n]/.test(value);
    const message = valid ? '' : 'Use até 500 caracteres, sem aspas ou quebras de linha.';
    input.classList.toggle('invalid', !valid);
    input.setAttribute('aria-invalid', String(!valid));
    input.setCustomValidity(message);
    document.querySelector(`#${input.id}Error`).textContent = message;
    return valid;
  };

  const validateAttemptLimit = () => {
    const value = Number(attemptLimitInput.value);
    const valid = Number.isInteger(value) && value >= 0 && value <= 9;
    const message = valid ? '' : 'Escolha um número inteiro entre 0 e 9.';
    attemptLimitInput.classList.toggle('invalid', !valid);
    attemptLimitInput.setAttribute('aria-invalid', String(!valid));
    attemptLimitInput.setCustomValidity(message);
    document.querySelector('#ivrAttemptLimitError').textContent = message;
    return valid;
  };

  const setEmailFieldValidity = (input, valid, message) => {
    input.classList.toggle('invalid', !valid);
    input.setAttribute('aria-invalid', String(!valid));
    input.setCustomValidity(valid ? '' : message);
    document.querySelector(`#${input.id}Error`).textContent = valid ? '' : message;
    return valid;
  };

  const validateEmailConfiguration = (enabled) => {
    if (!enabled) {
      [
        emailSenderNameInput,
        emailSenderUserInput,
        emailRecipientInput,
        emailCcInput,
        emailSubjectInput
      ].forEach((input) => setEmailFieldValidity(input, true, ''));
      return true;
    }

    const emailPattern = /^[^\s@,;]+@[^\s@,;]+\.[^\s@,;]+$/;
    const senderName = emailSenderNameInput.value.trim();
    const senderUser = emailSenderUserInput.value.trim();
    const recipient = emailRecipientInput.value.trim();
    const ccRecipients = emailCcInput.value
      .split(/[;,]/)
      .map((address) => address.trim())
      .filter(Boolean);
    const subject = emailSubjectInput.value.trim();

    const senderNameValid = senderName.length > 0
      && senderName.length <= 100
      && !/[\r\n]/.test(senderName);
    const senderUserValid = /^[A-Za-z0-9._-]{1,64}$/.test(senderUser);
    const recipientValid = emailPattern.test(recipient);
    const ccValid = ccRecipients.every((address) => emailPattern.test(address));
    const subjectValid = subject.length > 0
      && subject.length <= 200
      && !/[\r\n]/.test(subject);

    setEmailFieldValidity(
      emailSenderNameInput,
      senderNameValid,
      'Informe o nome do remetente, com até 100 caracteres.'
    );
    setEmailFieldValidity(
      emailSenderUserInput,
      senderUserValid,
      'Informe somente a parte antes de @niceincontact.com.'
    );
    setEmailFieldValidity(
      emailRecipientInput,
      recipientValid,
      'Informe um endereço de email válido.'
    );
    setEmailFieldValidity(
      emailCcInput,
      ccValid,
      'Separe endereços válidos por vírgula ou ponto e vírgula.'
    );
    setEmailFieldValidity(
      emailSubjectInput,
      subjectValid,
      'Informe o assunto, com até 200 caracteres.'
    );
    return senderNameValid && senderUserValid && recipientValid && ccValid && subjectValid;
  };

  const renderIvrCaseGenerator = () => {
    updateSectorRows();
    const routingMode = routingModeInputs.find((input) => input.checked)?.value || 'direct';
    const usesCase = routingMode === 'case';
    const scriptPointMode = scriptPointModeInput.value;
    const usesScriptPointRunsub = scriptPointMode === 'runsub';
    const canSendSpEmail = scriptPointMode === 'snippet';
    if (!canSendSpEmail) sendSpEmailInput.checked = false;
    const sendSpEmail = canSendSpEmail && sendSpEmailInput.checked;
    const exceptionMode = exceptionModeInput.value;
    const usesExceptionRunsub = exceptionMode === 'runsub';
    routingVariableInput.disabled = !usesCase;
    routingVariableField.hidden = !usesCase;
    routingModeNote.textContent = usesCase
      ? 'O COPYCOLA usará MENU → SNIPPET Trata Menu → CASE para distribuir todas as rotas.'
      : 'O COPYCOLA usará Cases, Default e Timeout da própria action MENU.';
    sectorRoutingHint.textContent = usesCase
      ? 'Cada linha vira uma saída da action CASE.'
      : 'Cada linha vira uma saída numerada do próprio MENU.';
    logicPreviewDescription.textContent = usesCase
      ? 'Mostra o setVars, o tratamento do MENU e a árvore criada no CASE.'
      : 'Mostra as opções, o Default e o Timeout conectados diretamente pelo MENU.';
    runsubPathInput.disabled = !usesScriptPointRunsub;
    runsubPathField.hidden = !usesScriptPointRunsub;
    emailConfigSection.hidden = !canSendSpEmail;
    emailConfigFields.hidden = !sendSpEmail;
    emailConfigNote.hidden = !sendSpEmail;
    [
      emailSenderNameInput,
      emailSenderUserInput,
      emailRecipientInput,
      emailCcInput,
      emailSubjectInput
    ].forEach((input) => {
      input.disabled = !sendSpEmail;
    });
    rejectionRunsubPathInput.disabled = !usesExceptionRunsub;
    silenceRunsubPathInput.disabled = !usesExceptionRunsub;
    rejectionRunsubPathField.hidden = !usesExceptionRunsub;
    silenceRunsubPathField.hidden = !usesExceptionRunsub;
    subscriptPayloads.hidden = !usesExceptionRunsub;

    const menuVariableValid = validateVariable(menuVariableInput);
    let routingVariableValid = true;
    if (usesCase) {
      routingVariableValid = validateVariable(routingVariableInput);
    } else {
      routingVariableInput.classList.remove('invalid');
      routingVariableInput.setAttribute('aria-invalid', 'false');
      routingVariableInput.setCustomValidity('');
      document.querySelector('#ivrRoutingVariableError').textContent = '';
    }
    const audiosPathValid = validatePathValue(audiosPathInput);
    const scriptsPathValid = validatePathValue(scriptsPathInput);
    const attemptLimitValid = validateAttemptLimit();
    const { valid: sectorsValid, sectors } = validateSectors();
    const runsubPathValid = validateRunsubPath(
      runsubPathInput,
      usesScriptPointRunsub,
      'ivrRunsubPathError',
      '{global:caminho}MarkScriptPoint'
    );
    const rejectionRunsubPathValid = validateRunsubPath(
      rejectionRunsubPathInput,
      usesExceptionRunsub,
      'ivrRejectionRunsubPathError',
      '{global:caminho}Script_REJ'
    );
    const silenceRunsubPathValid = validateRunsubPath(
      silenceRunsubPathInput,
      usesExceptionRunsub,
      'ivrSilenceRunsubPathError',
      '{global:caminho}Script_SIL'
    );
    const emailConfigurationValid = validateEmailConfiguration(sendSpEmail);
    const valid = menuVariableValid && routingVariableValid
      && audiosPathValid && scriptsPathValid && attemptLimitValid
      && sectorsValid && runsubPathValid
      && rejectionRunsubPathValid && silenceRunsubPathValid
      && emailConfigurationValid;
    copyPayloadButton.disabled = !valid;
    copyRejectionPayloadButton.disabled = !valid;
    copySilencePayloadButton.disabled = !valid;

    if (!valid) {
      generatorStatus.textContent = 'Corrija os campos destacados para gerar o fluxo.';
      return;
    }

    const menuVariable = menuVariableInput.value.trim();
    const routingVariable = routingVariableInput.value.trim();
    const { payload, setVarsCode, treatMenuCode } = buildIvrCasePayload({
      menuVariable,
      routingVariable,
      audiosPath: audiosPathInput.value.trim(),
      scriptsPath: scriptsPathInput.value.trim(),
      environment: environmentInput.value,
      attemptLimit: Number(attemptLimitInput.value),
      exceptionMode,
      rejectionRunsubPath: rejectionRunsubPathInput.value.trim(),
      silenceRunsubPath: silenceRunsubPathInput.value.trim(),
      routingMode,
      scriptPointMode,
      runsubPath: runsubPathInput.value.trim(),
      sendSpEmail,
      emailSenderName: emailSenderNameInput.value.trim(),
      emailSenderAddress: `${emailSenderUserInput.value.trim()}@niceincontact.com`,
      emailRecipient: emailRecipientInput.value.trim(),
      emailCc: emailCcInput.value.trim(),
      emailSubject: emailSubjectInput.value.trim(),
      sectors
    });
    const attemptLimit = Number(attemptLimitInput.value);
    let rejectionPayload = null;
    let silencePayload = null;
    let allPayloadsValid = validateGeneratedPayload(
      payload,
      routingVariable,
      exceptionMode,
      routingMode,
      sendSpEmail
    );
    if (usesExceptionRunsub) {
      rejectionPayload = buildExceptionSubscriptPayload('rej', attemptLimit);
      silencePayload = buildExceptionSubscriptPayload('sil', attemptLimit);
      allPayloadsValid = allPayloadsValid
        && validateExceptionSubscriptPayload(
          rejectionPayload,
          'global:tentativas_rej',
          attemptLimit
        )
        && validateExceptionSubscriptPayload(
          silencePayload,
          'global:tentativas_sil',
          attemptLimit
        );
    }
    if (!allPayloadsValid) {
      copyPayloadButton.disabled = true;
      copyRejectionPayloadButton.disabled = true;
      copySilencePayloadButton.disabled = true;
      generatorStatus.textContent = 'Não foi possível validar todas as conexões do fluxo.';
      return;
    }

    const routePreview = sectors.map((sector, index) => {
      const scriptPoint = scriptPointMode === 'none'
        ? ''
        : ` → ${scriptPointMode.toUpperCase()} SP${String(index + 1).padStart(3, '0')}`;
      const routeSource = usesCase ? `CASE "${sector.name}"` : `MENU Case ${index + 1}`;
      return `// ${routeSource}${scriptPoint} → ${sector.destination.toUpperCase()}`;
    });
    const preview = [
      '// BEGIN → SNIPPET setVars → VOICEPARAMS → MENU',
      '',
      '// SNIPPET: setVars',
      setVarsCode,
      '',
      ...(usesCase ? [
        '// SNIPPET: Trata Menu',
        treatMenuCode,
        '',
        '// CASE: árvore de destinos'
      ] : [
        '// MENU: roteamento nativo, sem SNIPPET Trata Menu e sem action CASE',
        '// Default → incrementa global:tentativas_rej',
        '// Timeout → incrementa global:tentativas_sil'
      ]),
      ...routePreview,
      ...(usesExceptionRunsub ? [
        '',
        `// rej → RUNSUB "${rejectionRunsubPathInput.value.trim()}" → MENU`,
        `// sil → RUNSUB "${silenceRunsubPathInput.value.trim()}" → MENU`,
        '',
        `// Subscript REJ: global:tentativas_rej > ${attemptLimit}`,
        '// False → PLAY invalido.wav → RETURN',
        '// True → PLAY finaliza_invalido.wav → HANGUP',
        '',
        `// Subscript SIL: global:tentativas_sil > ${attemptLimit}`,
        '// False → PLAY silencio.wav → RETURN',
        '// True → PLAY finaliza_silencio.wav → HANGUP'
      ] : [
        '',
        `// maxREJ: global:tentativas_rej > ${attemptLimit}`,
        '// False → PLAY "Opção inválida..." → MENU',
        '// True → PLAY de finalização → HANGUP',
        '',
        `// maxSIL: global:tentativas_sil > ${attemptLimit}`,
        '// False → PLAY "Olá, você ainda está aí?" → MENU',
        '// True → PLAY de finalização → HANGUP'
      ]),
      ...(sendSpEmail ? [
        '',
        '// Evento independente abaixo do fluxo',
        '// ONRELEASE → EMAIL',
        `// De: ${emailSenderNameInput.value.trim()} <${emailSenderUserInput.value.trim()}@niceincontact.com>`,
        `// Para: ${emailRecipientInput.value.trim()}`,
        `// Assunto: ${emailSubjectInput.value.trim()}`,
        '// Corpo: Horário da chamada: {inicioChamadaFormatada} | Script Points: {lista_sp}'
      ] : [])
    ].join('\r\n');
    highlightIvrSnippet(preview);
    payloadPreview.textContent = formatStudioCopyPayload(payload);
    if (usesExceptionRunsub) {
      rejectionPayloadPreview.textContent = formatStudioCopyPayload(rejectionPayload);
      silencePayloadPreview.textContent = formatStudioCopyPayload(silencePayload);
      generatorStatus.textContent = `3 COPYCOLAs validados: principal com ${payload.Actions.length} actions, REJ e SIL com 6 actions cada.`;
    } else {
      generatorStatus.textContent = `${payload.Actions.length} actions validadas, sem referências órfãs.`;
    }
  };

  const createSectorRow = () => {
    const templateRow = sectorList.querySelector('[data-sector-row]');
    const row = templateRow.cloneNode(true);
    const sectorNumber = getSectors().length + 1;
    row.querySelector('[data-sector-name]').value = `setor_${sectorNumber}`;
    row.querySelector('[data-sector-destination]').value = 'play';
    row.querySelector('[data-sector-path]').value = `{global:caminho}Script_setor_${sectorNumber}`;
    row.querySelector('[data-sector-path-error]').textContent = '';
    row.querySelector('[data-sector-error]').textContent = '';
    sectorList.append(row);
    updateSectorRows();
    row.querySelector('[data-sector-name]').focus();
    renderIvrCaseGenerator();
  };

  addSectorButton.addEventListener('click', () => {
    if (getSectors().length < 9) createSectorRow();
  });
  sectorList.addEventListener('click', (event) => {
    const removeButton = event.target.closest('[data-remove-sector]');
    if (!removeButton || getSectors().length === 1) return;
    removeButton.closest('[data-sector-row]').remove();
    renderIvrCaseGenerator();
  });
  ivrCaseGeneratorForm.addEventListener('input', renderIvrCaseGenerator);
  ivrCaseGeneratorForm.addEventListener('change', renderIvrCaseGenerator);
  renderIvrCaseGenerator();
}

document.querySelectorAll('[data-audio]').forEach((button) => {
  const audio = document.getElementById(button.dataset.audio);
  if (!audio) return;
  const update = (playing) => {
    button.setAttribute('aria-pressed', String(playing));
    button.querySelector('span:first-child').textContent = playing ? 'Ⅱ' : '▶';
    button.querySelector('span:last-child').textContent = playing ? 'Pausar' : 'Ouvir';
  };
  button.addEventListener('click', async () => {
    if (!audio.paused) { audio.pause(); update(false); return; }
    try { await audio.play(); update(true); }
    catch { showToast('O navegador bloqueou a reprodução do áudio.'); }
  });
  audio.addEventListener('ended', () => update(false));
  audio.addEventListener('error', () => { update(false); showToast('Não foi possível carregar o áudio.'); });
});

const quizForm = document.querySelector('#quizForm');
if (quizForm) {
  const answers = { q1: 'B', q2: 'A', q3: 'A', q4: 'A', q5: 'B', q6: 'A', q7: 'B', q8: 'B' };
  const explanations = {
    q1: 'Objetos DYNAMIC usam notação por ponto dentro das chaves.',
    q2: 'FOREACH percorre cada item da lista diretamente.',
    q3: 'RETURN deve ser a última instrução executável da função.',
    q4: 'A sintaxe do Studio usa SWITCH, CASE e blocos com chaves.',
    q5: 'dow retorna um número que representa o dia da semana.',
    q6: 'split converte o delimitador informado para a lista esperada.',
    q7: 'A comparação com string vazia é a forma direta nesse caso.',
    q8: 'savetodb é aplicado diretamente à variável global.'
  };
  const updateProgress = () => {
    const count = Object.keys(answers).filter((name) => quizForm.querySelector(`input[name="${name}"]:checked`)).length;
    document.querySelector('#quizProgress').textContent = `${count} de 8 respondidas.`;
  };
  quizForm.addEventListener('change', updateProgress);
  quizForm.addEventListener('submit', (event) => {
    event.preventDefault();
    let score = 0;
    Object.entries(answers).forEach(([name, answer]) => {
      const card = quizForm.querySelector(`[data-question="${name}"]`);
      const selected = quizForm.querySelector(`input[name="${name}"]:checked`);
      const feedback = document.querySelector(`#feedback-${name}`);
      const correct = selected?.value === answer;
      if (correct) score += 1;
      card.classList.toggle('correct', correct);
      card.classList.toggle('incorrect', !correct);
      feedback.textContent = correct ? `Correto. ${explanations[name]}` : `Resposta correta: ${answer}. ${explanations[name]}`;
    });
    const result = document.querySelector('#quizResult');
    result.className = `quiz-result show ${score >= 6 ? 'success' : 'review'}`;
    result.innerHTML = `<strong>${score}/8</strong><span>${score === 8 ? 'Excelente domínio do conteúdo.' : score >= 6 ? 'Ótimo resultado. Revise os poucos pontos destacados.' : 'Continue praticando e revise os tópicos destacados.'}</span>`;
    result.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });
}

const courseScope = document.querySelector('[data-course-scope]')?.dataset.courseScope || 'genesys';
const progressKey = courseScope === 'studio'
  ? 'nice-desktop-studio-completed-modules'
  : 'genesys-composer-completed-modules';
function getCompletedModules() {
  try {
    const completed = JSON.parse(localStorage.getItem(progressKey) || '[]');
    return Array.isArray(completed)
      ? [...new Set(completed.filter((moduleId) => typeof moduleId === 'string'))]
      : [];
  }
  catch { return []; }
}

function renderCourseProgress() {
  const completed = getCompletedModules();
  document.querySelectorAll('[data-module-card]').forEach((card) => {
    const done = completed.includes(card.dataset.moduleCard);
    card.classList.toggle('completed', done);
    card.querySelector('.module-state').textContent = done ? '✓' : '↗';
  });
  const progress = document.querySelector('[data-course-progress]');
  if (progress) {
    const total = document.querySelectorAll('[data-module-card]').length;
    const count = Math.min(completed.length, total);
    progress.querySelector('[data-progress-count]').textContent = count;
    progress.querySelector('[data-progress-bar]').style.width = `${total ? (count / total) * 100 : 0}%`;
    progress.querySelector('[role="progressbar"]').setAttribute('aria-valuenow', String(count));
  }

  const continuePanel = document.querySelector('[data-continue-learning]');
  const moduleCards = [...document.querySelectorAll('[data-module-card]')];
  if (continuePanel && moduleCards.length) {
    continuePanel.hidden = completed.length === 0;
    const nextModule = moduleCards.find((card) => !completed.includes(card.dataset.moduleCard));
    const title = continuePanel.querySelector('[data-continue-title]');
    const meta = continuePanel.querySelector('[data-continue-meta]');
    const link = continuePanel.querySelector('[data-continue-link]');
    if (nextModule) {
      title.textContent = nextModule.querySelector('h3')?.textContent.trim() || 'Próximo módulo';
      meta.textContent = `${Math.min(completed.length, moduleCards.length)} de ${moduleCards.length} módulos concluídos`;
      link.href = nextModule.href;
      link.textContent = 'Continuar →';
    } else {
      title.textContent = 'Trilha concluída';
      meta.textContent = `${moduleCards.length} de ${moduleCards.length} módulos concluídos`;
      link.href = courseScope === 'studio' ? '/#referencia' : '/genesys-composer#palette-actions';
      link.textContent = 'Explorar a referência →';
    }
  }
}

document.querySelectorAll('[data-complete-module]').forEach((button) => {
  const moduleId = button.dataset.completeModule;
  const renderButton = () => {
    const done = getCompletedModules().includes(moduleId);
    button.classList.toggle('completed', done);
    button.setAttribute('aria-pressed', String(done));
    button.querySelector('span:last-child').textContent = done ? 'Módulo concluído' : 'Marcar como concluído';
  };
  button.addEventListener('click', () => {
    const completed = getCompletedModules();
    const next = completed.includes(moduleId) ? completed.filter((id) => id !== moduleId) : [...completed, moduleId];
    try { localStorage.setItem(progressKey, JSON.stringify(next)); } catch { showToast('Não foi possível salvar o progresso.'); }
    renderButton();
    renderCourseProgress();
    showToast(next.includes(moduleId) ? 'Módulo marcado como concluído.' : 'Módulo removido do progresso.');
  });
  renderButton();
});
renderCourseProgress();

const comparisonSearch = document.querySelector('#comparisonSearch');
const comparisonCards = [...document.querySelectorAll('[data-comparison-card]')];
const comparisonFilters = [...document.querySelectorAll('[data-comparison-filter]')];
if (comparisonCards.length) {
  let activeComparisonFilter = 'todos';
  const normalizeText = (value) => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const filterComparisons = () => {
    const query = normalizeText(comparisonSearch?.value.trim() || '');
    let visible = 0;
    comparisonCards.forEach((card) => {
      const matchesCategory = activeComparisonFilter === 'todos' || card.dataset.category === activeComparisonFilter;
      const matchesQuery = !query || normalizeText(card.textContent).includes(query);
      card.hidden = !(matchesCategory && matchesQuery);
      if (!card.hidden) visible += 1;
    });
    document.querySelector('[data-comparison-count]').textContent = visible;
    document.querySelector('[data-comparison-empty]').hidden = visible !== 0;
  };
  comparisonSearch?.addEventListener('input', filterComparisons);
  comparisonFilters.forEach((button) => {
    button.addEventListener('click', () => {
      activeComparisonFilter = button.dataset.comparisonFilter;
      comparisonFilters.forEach((item) => {
        const active = item === button;
        item.classList.toggle('active', active);
        item.setAttribute('aria-pressed', String(active));
      });
      filterComparisons();
    });
  });
}
