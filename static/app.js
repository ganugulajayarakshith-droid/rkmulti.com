'use strict';

const API = '/api/v1';
const STAGES = ['new', 'accepted', 'preparing', 'ready', 'out_for_delivery', 'delivered'];
const STAGE_LABELS = {
  new: 'NEW',
  accepted: 'ACCEPTED',
  preparing: 'PREPARING',
  ready: 'READY',
  out_for_delivery: 'OUT FOR DELIVERY',
  delivered: 'DELIVERED'
};

// The four core divisions of Rathnakrishna Multi Pvt Ltd.
const DIVISIONS = [
  {
    id: 'agriculture',
    name: 'Agriculture',
    icon: '🌾',
    tagline: 'Farm-fresh vegetables & fruits',
    description: 'Direct-from-farm fresh produce — vegetables and fruits sourced daily and delivered at their freshest.',
    business_lines: ['veg', 'fruits']
  },
  {
    id: 'food-processing',
    name: 'Food Processing',
    icon: '🏭',
    tagline: 'Processed, packed & purified',
    description: 'Dehydrated foods, RO water and alkaline water — processed, packaged and quality-checked in-house.',
    business_lines: ['dehydration', 'ro_water', 'alkaline_water']
  },
  {
    id: 'retail',
    name: 'Retail',
    icon: '🛒',
    tagline: 'Kirana & everyday grocery',
    description: 'Packaged goods and everyday grocery essentials for households, delivered through our retail network.',
    business_lines: ['kirana', 'laundry']
  },
  {
    id: 'corporate',
    name: 'Corporate Trading',
    icon: '🤝',
    tagline: 'Bulk supply & B2B trading',
    description: 'Bulk supply, wholesale trading and corporate procurement across all our product lines.',
    business_lines: []
  }
];

// Business line → label / icon / division mapping (for product cards).
const BUSINESS_LINES = {
  veg: { label: 'Vegetables', icon: '🥬', division: 'agriculture' },
  fruits: { label: 'Fruits', icon: '🍎', division: 'agriculture' },
  kirana: { label: 'Kirana / Grocery', icon: '🛒', division: 'retail' },
  ro_water: { label: 'RO Water', icon: '💧', division: 'food-processing' },
  alkaline_water: { label: 'Alkaline Water', icon: '💧', division: 'food-processing' },
  laundry: { label: 'Laundry Services', icon: '🧺', division: 'retail' },
  dehydration: { label: 'Dehydrated Foods', icon: '🥫', division: 'food-processing' }
};

function businessLabel(bl) {
  const entry = BUSINESS_LINES[bl];
  return entry ? entry.label : (bl || 'General');
}
function businessIcon(bl) {
  const entry = BUSINESS_LINES[bl];
  return entry ? entry.icon : '📦';
}
function divisionForBusinessLine(bl) {
  const entry = BUSINESS_LINES[bl];
  return entry ? entry.division : 'corporate';
}
function divisionById(id) {
  return DIVISIONS.find((d) => d.id === id) || null;
}

// Category id → friendly label (used by product cards + category filters).
const CATEGORIES = {
  veg: 'Vegetables',
  fruits: 'Fruits',
  kirana: 'Kirana / Grocery',
  water: 'Water',
  dehydration: 'Dehydrated Foods',
  laundry: 'Laundry'
};
function categoryLabel(id) {
  return CATEGORIES[id] || (id ? id.replace(/_/g, ' ') : 'General');
}

// App state.
let currentView = 'home';
let cart = [];
let currentRestaurant = null;
let currentKitchenRestaurant = null;
let vegFilter = 'all';
let tracking = false;
let trackerTimer = null;
let ordersTimer = null;
let ordersFailures = 0;
let paymentMethod = 'cod';

// Product catalog + product cart state (independent of the restaurant menu cart).
let productCart = [];
let catalogProducts = [];
let catalogDivision = 'all';
let catalogCategory = 'all';
let catalogQuery = '';
let catalogSort = 'featured';
let serverCartId = localStorage.getItem('rkmulti_cart_id') || null;
let addresses = [];
let selectedAddressId = null;
let authMode = 'login';
let adminTab = 'products';

// Auth/session state (persisted in localStorage for the demo PWA).
let session = loadSession();
const UPI_ID = 'rkmulti@upi';

function loadSession() {
  try {
    return JSON.parse(localStorage.getItem('rkmulti_session') || 'null') || { token: null, user: null };
  } catch (e) {
    return { token: null, user: null };
  }
}

function saveSession() {
  try { localStorage.setItem('rkmulti_session', JSON.stringify(session)); } catch (e) {}
}

function isLoggedIn() { return !!(session && session.user); }
function hasRole(role) { return !!(session && session.user && (session.user.roles || []).includes(role)); }
function currentCustomerId() {
  return (session && session.user && session.user.customer_id) || 'cust_demo';
}

const $ = (id) => document.getElementById(id);

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text != null) node.textContent = text;
  return node;
}

function inr(value) {
  return '₹' + Number(value).toFixed(2);
}

async function api(path, options) {
  const res = await fetch(API + path, options);
  if (!res.ok) {
    let detail = res.statusText;
    try { const data = await res.json(); detail = data.detail || detail; } catch (e) {}
    throw new Error(detail);
  }
  return res.json();
}

function authHeaders(extra) {
  const headers = Object.assign({}, extra || {});
  if (session && session.token) headers['Authorization'] = 'Bearer ' + session.token;
  return headers;
}

async function adminApi(path, options) {
  options = options || {};
  options.headers = authHeaders(options.headers);
  return api(path, options);
}

function toast(message) {
  const node = $('toast');
  node.textContent = message;
  node.classList.remove('hidden');
  clearTimeout(node._t);
  node._t = setTimeout(() => node.classList.add('hidden'), 2600);
}

function setLoading(box, text) {
  box.innerHTML = '';
  box.appendChild(el('p', 'muted loading', text || 'Loading…'));
}

function errorBox(box, message, retry) {
  box.innerHTML = '';
  box.appendChild(el('p', 'muted', message));
  if (retry) {
    const btn = el('button', 'btn small', 'Retry');
    btn.addEventListener('click', retry);
    box.appendChild(btn);
  }
}

function vegBadge(isVeg) {
  return el('span', 'badge ' + (isVeg ? 'veg' : 'nonveg'), isVeg ? 'VEG' : 'NON-VEG');
}

function cartCount() { return cart.reduce((n, c) => n + c.quantity, 0); }
function cartTotal() { return cart.reduce((t, c) => t + Number(c.price) * c.quantity, 0); }
function productCartCount() { return productCart.reduce((n, c) => n + c.quantity, 0); }
function productCartTotal() { return productCart.reduce((t, c) => t + Number(c.price) * c.quantity, 0); }

function renderCartBadges() {
  const n = cartCount() + productCartCount();
  const hb = $('header-cart-badge');
  const bb = $('bottom-cart-badge');
  if (hb) { hb.textContent = n; hb.classList.toggle('hidden', n === 0); }
  if (bb) { bb.textContent = n; bb.classList.toggle('hidden', n === 0); }
}

/* ================= ROUTER / NAVIGATION ================= */

function setView(view, arg) {
  if (view === 'kitchen' && !hasRole('vendor') && !hasRole('kitchen')) {
    openAuthPanel();
    toast('Login as a vendor/kitchen to manage orders');
    return;
  }
  if (view === 'admin' && !hasRole('admin')) {
    openAuthPanel();
    toast('Login as an admin to open the seller panel');
    return;
  }
  if (view === 'account') { openAuthPanel(); return; }
  if (view === 'cart') { openProductCart(); return; }

  currentView = view;
  document.querySelectorAll('.view').forEach((v) => v.classList.remove('active'));
  const target = $('view-' + view);
  if (target) target.classList.add('active');
  document.querySelectorAll('[data-nav]').forEach((a) => a.classList.toggle('active', a.dataset.nav === view));
  $('cart').classList.add('hidden');
  stopOrdersPolling();

  if (view === 'home') renderHome();
  else if (view === 'divisions') renderDivisions(arg);
  else if (view === 'about') renderAbout();
  else if (view === 'shop') refreshCustomer();
  else if (view === 'orders') { loadOrderHistory(); startOrdersPolling(); }
  else if (view === 'kitchen') refreshKitchen();
  else if (view === 'admin') refreshAdmin();
  else if (view === 'search') renderSearch(arg);

  window.scrollTo(0, 0);
}

document.querySelectorAll('[data-nav]').forEach((a) => {
  a.addEventListener('click', (e) => {
    e.preventDefault();
    setView(a.dataset.nav);
  });
});

// Search bar.
const searchInput = $('search-input');
const searchBtn = $('search-btn');
function doSearch() {
  const q = (searchInput.value || '').trim();
  setView('search', q);
}
if (searchBtn) searchBtn.addEventListener('click', doSearch);
if (searchInput) searchInput.addEventListener('keydown', (e) => { if (e.key === 'Enter') doSearch(); });

/* ================= AUTH ================= */

function renderAuthChip() {
  const chip = $('auth-chip');
  if (!chip) return;
  document.querySelectorAll('.admin-only').forEach((n) => n.classList.toggle('hidden', !hasRole('admin')));
  if (isLoggedIn()) {
    const user = session.user;
    let roleLabel = 'Customer';
    if (hasRole('admin')) roleLabel = 'Admin';
    else if (hasRole('vendor') || hasRole('kitchen')) roleLabel = 'Kitchen';
    chip.textContent = user.username + ' · ' + roleLabel;
    chip.classList.add('logged-in');
  } else {
    chip.textContent = 'Login';
    chip.classList.remove('logged-in');
  }
}

const authChip = $('auth-chip');
if (authChip) {
  authChip.addEventListener('click', () => {
    if (isLoggedIn()) doLogout(); else openAuthPanel();
  });
}

function openAuthPanel() {
  const panel = $('auth-panel');
  panel.innerHTML = '';
  const inner = el('div', 'sheet-inner');

  if (isLoggedIn()) {
    const user = session.user;
    inner.appendChild(el('h2', null, 'Account'));
    inner.appendChild(el('div', 'muted', 'Logged in as ' + user.username));
    if (user.email) inner.appendChild(el('div', 'muted', user.email));
    if (user.phone) inner.appendChild(el('div', 'muted', user.phone));
    inner.appendChild(el('div', 'badge open', (hasRole('vendor') || hasRole('kitchen')) ? 'Kitchen / Vendor' : 'Customer'));
    const logout = el('button', 'btn danger wide', 'Log out');
    logout.addEventListener('click', () => { panel.classList.add('hidden'); doLogout(); });
    inner.appendChild(logout);
    const close = el('button', 'btn ghost wide', 'Close');
    close.addEventListener('click', () => panel.classList.add('hidden'));
    inner.appendChild(close);
    panel.appendChild(inner);
    panel.classList.remove('hidden');
    panel.onclick = (e) => { if (e.target === panel) panel.classList.add('hidden'); };
    return;
  }

  renderAuthForm(inner, panel);
  panel.appendChild(inner);
  panel.classList.remove('hidden');
  panel.onclick = (e) => { if (e.target === panel) panel.classList.add('hidden'); };
}

function renderAuthForm(inner, panel) {
  const isRegister = authMode === 'register';
  inner.appendChild(el('h2', null, isRegister ? 'Create account' : 'Login'));

  const form = el('div', 'auth-form');
  const nameInput = el('input', 'input');
  nameInput.placeholder = 'Full name';
  const usernameInput = el('input', 'input');
  usernameInput.placeholder = 'Username';
  const idInput = el('input', 'input');
  idInput.placeholder = 'Phone or email';
  const pwInput = el('input', 'input');
  pwInput.type = 'password';
  pwInput.placeholder = 'Password';

  if (isRegister) {
    form.appendChild(nameInput);
    form.appendChild(usernameInput);
  }
  form.appendChild(idInput);
  form.appendChild(pwInput);

  const submit = el('button', 'btn primary wide', isRegister ? 'Create account' : 'Login');
  submit.addEventListener('click', async () => {
    const val = idInput.value.trim();
    const pw = pwInput.value;
    if (!val) { toast('Enter phone or email'); return; }
    if (!pw) { toast('Enter a password'); return; }
    try {
      if (isRegister) {
        const username = usernameInput.value.trim();
        if (!username) { toast('Enter a username'); return; }
        const body = { username: username, password: pw, name: nameInput.value.trim() || username };
        if (val.includes('@')) body.email = val; else body.phone = val;
        await doRegister(body);
      } else {
        const body = { password: pw };
        if (val.includes('@')) body.email = val; else body.phone = val;
        await doLogin(body);
      }
      panel.classList.add('hidden');
    } catch (e) { toast(e.message); }
  });
  form.appendChild(submit);
  inner.appendChild(form);

  const switchRow = el('div', 'row');
  const switchBtn = el('button', 'back', isRegister ? 'Already have an account? Login' : 'New here? Create account');
  switchBtn.addEventListener('click', () => {
    authMode = isRegister ? 'login' : 'register';
    openAuthPanel();
  });
  switchRow.appendChild(switchBtn);
  inner.appendChild(switchRow);

  inner.appendChild(el('p', 'muted', 'Demo quick login'));
  const quickRow = el('div', 'row');
  const qCustomer = el('button', 'btn outline', 'Customer');
  const qKitchen = el('button', 'btn outline', 'Kitchen');
  const qAdmin = el('button', 'btn outline', 'Admin');
  qCustomer.addEventListener('click', () => doQuickLogin('customer').then(() => panel.classList.add('hidden')).catch((e) => toast(e.message)));
  qKitchen.addEventListener('click', () => doQuickLogin('kitchen').then(() => panel.classList.add('hidden')).catch((e) => toast(e.message)));
  qAdmin.addEventListener('click', () => doLogin({ username: 'admin', password: 'admin123' }).then(() => panel.classList.add('hidden')).catch((e) => toast(e.message)));
  quickRow.appendChild(qCustomer);
  quickRow.appendChild(qKitchen);
  quickRow.appendChild(qAdmin);
  inner.appendChild(quickRow);

  const close = el('button', 'btn ghost wide', 'Close');
  close.addEventListener('click', () => panel.classList.add('hidden'));
  inner.appendChild(close);
}

async function doRegister(body) {
  await api('/auth/register', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  await doLogin({ username: body.username, password: body.password });
}

async function refreshSession() {
  if (!session || !session.token) { renderAuthChip(); return; }
  try {
    const user = await api('/auth/me', { headers: { 'Authorization': 'Bearer ' + session.token } });
    session.user = user;
    saveSession();
  } catch (e) {
    session = { token: null, user: null };
    saveSession();
  }
  renderAuthChip();
}

async function doLogin(body) {
  const data = await api('/auth/login', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  applyLogin(data);
}

async function doQuickLogin(role) {
  const data = await api('/auth/quick-login', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ role: role }) });
  applyLogin(data);
}

function applyLogin(data) {
  session = { token: data.access_token, session_id: data.session_id, user: data.user };
  saveSession();
  renderAuthChip();
  toast('Logged in as ' + data.user.username);
  if (hasRole('vendor') || hasRole('kitchen')) setView('kitchen'); else setView('shop');
}

async function doLogout() {
  try {
    if (session && session.session_id) await api('/auth/logout?session_id=' + encodeURIComponent(session.session_id), { method: 'POST' });
  } catch (e) {}
  session = { token: null, user: null };
  saveSession();
  renderAuthChip();
  setView('home');
  toast('Logged out');
}

/* ================= HOME ================= */

function sectionTitle(text, linkLabel, onLink) {
  const head = el('div', 'section-head');
  head.appendChild(el('h2', 'section-title', text));
  if (linkLabel) {
    const link = el('button', 'back', linkLabel + ' →');
    link.addEventListener('click', onLink);
    head.appendChild(link);
  }
  return head;
}

function divisionCard(d, active) {
  const card = el('div', 'division-card' + (active ? ' active' : ''));
  const head = el('div', 'division-head');
  head.appendChild(el('span', 'division-icon', d.icon));
  head.appendChild(el('h3', 'division-name', d.name));
  card.appendChild(head);
  card.appendChild(el('div', 'division-tagline', d.tagline));
  card.appendChild(el('p', 'division-desc', d.description));
  card.addEventListener('click', () => setView('divisions', d.id));
  return card;
}

function priceLabel(p) {
  if (p.price == null) return 'Price on request';
  let s = inr(p.price);
  if (p.unit && p.unit !== 'piece') s += ' / ' + p.unit;
  return s;
}

function stockLabel(p) {
  if (p.stock == null) return 'In stock';
  if (p.stock <= 0) return 'Out of stock';
  return p.stock + ' in stock';
}

function stockBadge(p) {
  const available = p.stock == null || p.stock > 0;
  return el('span', 'badge ' + (available ? 'open' : 'closed'), available ? stockLabel(p) : 'Out of stock');
}

function productCard(p) {
  const card = el('div', 'product-card');
  const img = el('div', 'product-img');
  img.textContent = businessIcon(p.business_line);
  card.appendChild(img);

  const div = divisionById(divisionForBusinessLine(p.business_line));
  if (div) card.appendChild(el('span', 'badge division', div.name));

  card.appendChild(el('div', 'product-name', p.name));
  card.appendChild(el('div', 'product-meta', businessLabel(p.business_line) + (p.category_id ? ' · ' + categoryLabel(p.category_id) : '')));
  card.appendChild(el('div', 'product-price', priceLabel(p)));

  const stock = el('div', 'product-stock' + ((p.stock != null && p.stock <= 0) ? ' out' : ''), stockLabel(p));
  card.appendChild(stock);

  const purchasable = (p.stock == null || p.stock > 0) && p.price != null;
  const actions = el('div', 'product-actions');
  const add = el('button', 'btn small', 'Add to Cart');
  add.disabled = !purchasable;
  add.addEventListener('click', (e) => { e.stopPropagation(); addProductToCart(p, 1); });
  const view = el('button', 'btn ghost small', 'Details');
  view.addEventListener('click', (e) => { e.stopPropagation(); openProductDetail(p); });
  actions.appendChild(add);
  actions.appendChild(view);
  card.appendChild(actions);

  card.addEventListener('click', () => openProductDetail(p));
  return card;
}

function restaurantCard(r) {
  const card = el('div', 'card restaurant-card');
  const head = el('div', 'card-head');
  head.appendChild(el('h3', null, r.name));
  head.appendChild(el('span', 'badge ' + (r.is_open ? 'open' : 'closed'), r.is_open ? 'Open' : 'Closed'));
  card.appendChild(head);
  if (r.area) card.appendChild(el('div', 'prep', '📍 ' + r.area + ' · ~' + r.prep_time_mins + ' min'));
  card.appendChild(el('button', 'btn small wide', 'Order now'));
  card.addEventListener('click', () => { currentRestaurant = r; vegFilter = 'all'; setView('shop'); });
  return card;
}

function ctaBand() {
  const band = el('section', 'cta-band');
  band.appendChild(el('h2', null, 'Bulk & corporate enquiries'));
  band.appendChild(el('p', 'muted', 'Need wholesale supply or a corporate partnership? Our trading desk is ready to help.'));
  const row = el('div', 'hero-cta');
  const bulk = el('button', 'btn', 'Bulk enquiry');
  bulk.addEventListener('click', () => setView('about'));
  const contact = el('a', 'btn outline', 'Contact us');
  contact.href = 'mailto:sales@rkmulti.com?subject=Bulk%20Enquiry';
  row.appendChild(bulk);
  row.appendChild(contact);
  band.appendChild(row);
  return band;
}

async function renderHome() {
  const box = $('view-home');
  box.innerHTML = '';

  const hero = el('section', 'hero');
  hero.appendChild(el('h1', 'hero-title', 'Fresh produce, groceries & meals'));
  hero.appendChild(el('p', 'hero-sub', 'Agriculture · Food Processing · Retail · Corporate Trading — one platform from Rathnakrishna Multi Pvt Ltd.'));
  const heroCta = el('div', 'hero-cta');
  const shopBtn = el('button', 'btn hero-btn', 'Shop now');
  shopBtn.addEventListener('click', () => setView('shop'));
  const aboutBtn = el('button', 'btn outline hero-btn', 'About us');
  aboutBtn.addEventListener('click', () => setView('about'));
  heroCta.appendChild(shopBtn);
  heroCta.appendChild(aboutBtn);
  hero.appendChild(heroCta);
  box.appendChild(hero);

  box.appendChild(sectionTitle('Our divisions', 'View all', () => setView('divisions')));
  const dgrid = el('div', 'division-grid');
  DIVISIONS.forEach((d) => dgrid.appendChild(divisionCard(d)));
  box.appendChild(dgrid);

  box.appendChild(sectionTitle('Trending products'));
  const tgrid = el('div', 'product-grid');
  try {
    const data = await api('/products');
    const items = data.items || [];
    if (!items.length) tgrid.appendChild(el('p', 'muted', 'Products are being added — check back soon.'));
    items.forEach((p) => tgrid.appendChild(productCard(p)));
  } catch (e) {
    tgrid.appendChild(el('p', 'muted', 'Could not load trending products.'));
  }
  box.appendChild(tgrid);

  box.appendChild(sectionTitle('Popular kitchens', 'Order', () => setView('shop')));
  const kgrid = el('div', 'grid');
  try {
    const data = await api('/restaurants');
    const items = data.items || [];
    if (!items.length) kgrid.appendChild(el('p', 'muted', 'No kitchens yet.'));
    items.forEach((r) => kgrid.appendChild(restaurantCard(r)));
  } catch (e) {
    kgrid.appendChild(el('p', 'muted', 'Could not load kitchens.'));
  }
  box.appendChild(kgrid);

  box.appendChild(ctaBand());
}

/* ================= DIVISIONS / CATEGORIES ================= */

function renderDivisions(activeId) {
  catalogDivision = activeId || 'all';
  catalogCategory = 'all';
  catalogQuery = '';
  catalogSort = 'featured';

  const box = $('view-divisions');
  box.innerHTML = '';
  box.appendChild(el('h2', 'section-title', 'Product Catalog'));
  box.appendChild(el('p', 'muted', 'Browse by division, category or search, and sort by price.'));

  const tabs = el('div', 'filter-bar');
  [['all', 'All']].concat(DIVISIONS.map((d) => [d.id, d.name])).forEach(([id, label]) => {
    const chip = el('button', 'chip' + (catalogDivision === id ? ' active' : ''), label);
    chip.addEventListener('click', () => { catalogDivision = id; renderCatalogResults(); });
    tabs.appendChild(chip);
  });
  box.appendChild(tabs);

  const tools = el('div', 'catalog-tools');
  const search = el('input', 'input catalog-search');
  search.type = 'search';
  search.placeholder = 'Search products…';
  search.value = catalogQuery;
  search.addEventListener('input', () => { catalogQuery = search.value.trim(); renderCatalogResults(); });
  tools.appendChild(search);

  const sort = el('select', 'input catalog-sort');
  [['featured', 'Featured'], ['price_asc', 'Price: Low to High'], ['price_desc', 'Price: High to Low'], ['name_asc', 'Name: A to Z'], ['name_desc', 'Name: Z to A']].forEach(([val, label]) => {
    const opt = el('option', null, label);
    opt.value = val;
    sort.appendChild(opt);
  });
  sort.value = catalogSort;
  sort.addEventListener('change', () => { catalogSort = sort.value; renderCatalogResults(); });
  tools.appendChild(sort);
  box.appendChild(tools);

  const catBar = el('div', 'filter-bar catalog-cats');
  box.appendChild(catBar);

  const grid = el('div', 'product-grid');
  box.appendChild(grid);

  const summary = el('div', 'product-cart-summary hidden');
  box.appendChild(summary);

  fetchCatalog();
}

async function fetchCatalog() {
  try {
    const data = await api('/products');
    catalogProducts = data.items || [];
  } catch (e) {
    catalogProducts = [];
    toast('Could not load catalog');
  }
  renderCatalogResults();
}

function renderCatalogResults() {
  const box = $('view-divisions');
  const catBar = box.querySelector('.catalog-cats');
  const grid = box.querySelector('.product-grid');
  const summary = box.querySelector('.product-cart-summary');

  // Corporate Trading is B2B — bulk supply / enquiry instead of a product shelf.
  if (catalogDivision === 'corporate') {
    grid.innerHTML = '';
    grid.appendChild(renderCorporatePanel());
    catBar.innerHTML = '';
    renderProductCartSummary(summary);
    return;
  }

  let items = catalogProducts.slice();
  const division = divisionById(catalogDivision);
  if (division && division.business_lines.length) {
    items = items.filter((p) => division.business_lines.indexOf(p.business_line) !== -1);
  }

  // Rebuild contextual category chips from the division-scoped result set.
  const cats = ['all'].concat(Array.from(new Set(items.map((p) => p.category_id).filter(Boolean))));
  if (cats.indexOf(catalogCategory) === -1) catalogCategory = 'all';
  catBar.innerHTML = '';
  cats.forEach((cid) => {
    const chip = el('button', 'chip' + (catalogCategory === cid ? ' active' : ''), cid === 'all' ? 'All categories' : categoryLabel(cid));
    chip.addEventListener('click', () => { catalogCategory = cid; renderCatalogResults(); });
    catBar.appendChild(chip);
  });

  if (catalogCategory !== 'all') items = items.filter((p) => p.category_id === catalogCategory);

  if (catalogQuery) {
    const q = catalogQuery.toLowerCase();
    items = items.filter((p) => p.name.toLowerCase().indexOf(q) !== -1 || (p.sku || '').toLowerCase().indexOf(q) !== -1);
  }

  if (catalogSort === 'price_asc') items.sort((a, b) => (a.price == null) - (b.price == null) || (Number(a.price || 0) - Number(b.price || 0)));
  else if (catalogSort === 'price_desc') items.sort((a, b) => (a.price == null) - (b.price == null) || (Number(b.price || 0) - Number(a.price || 0)));
  else if (catalogSort === 'name_asc') items.sort((a, b) => a.name.localeCompare(b.name));
  else if (catalogSort === 'name_desc') items.sort((a, b) => b.name.localeCompare(a.name));

  grid.innerHTML = '';
  if (!items.length) grid.appendChild(el('p', 'muted', 'No products match your filters.'));
  items.forEach((p) => grid.appendChild(productCard(p)));

  renderProductCartSummary(summary);
}

function renderProductCartSummary(summaryEl) {
  summaryEl.innerHTML = '';
  if (productCart.length === 0) { summaryEl.classList.add('hidden'); return; }
  summaryEl.classList.remove('hidden');
  const info = el('div');
  info.appendChild(el('span', null, productCartCount() + (productCartCount() === 1 ? ' item' : ' items')));
  info.appendChild(el('span', 'product-cart-total', inr(productCartTotal())));
  summaryEl.appendChild(info);
  const btn = el('button', 'btn small', 'View product cart');
  btn.addEventListener('click', openProductCart);
  summaryEl.appendChild(btn);
}

function refreshProductCartUI() {
  const summary = $('view-divisions').querySelector('.product-cart-summary');
  if (summary) renderProductCartSummary(summary);
}

function renderCorporatePanel() {
  const panel = el('section', 'cta-band');
  panel.appendChild(el('h2', null, 'Corporate Trading — bulk supply & B2B'));
  panel.appendChild(el('p', 'muted', 'Wholesale agriculture produce, processed foods and retail grocery at scale for corporates, caterers, canteens and institutions.'));

  const perks = el('div', 'about-grid');
  const items = [
    ['📦', 'Wholesale pricing', 'Volume-based rates across every product line.'],
    ['🚛', 'Scheduled supply', 'Reliable, recurring delivery for institutions and canteens.'],
    ['📑', 'Credit & GST billing', 'Corporate credit terms and GST-compliant invoicing.']
  ];
  items.forEach(([icon, title, desc]) => {
    const card = el('div', 'card about-division');
    const head = el('div', 'division-head');
    head.appendChild(el('span', 'division-icon', icon));
    head.appendChild(el('h3', 'division-name', title));
    card.appendChild(head);
    card.appendChild(el('p', 'division-desc', desc));
    perks.appendChild(card);
  });
  panel.appendChild(perks);

  const formWrap = el('div', 'cta-band');
  formWrap.appendChild(el('h3', null, 'Submit a bulk enquiry / credit request'));
  const form = el('div', 'auth-form');
  const nameInput = el('input', 'input'); nameInput.placeholder = 'Your name *';
  const companyInput = el('input', 'input'); companyInput.placeholder = 'Company (optional)';
  const phoneInput = el('input', 'input'); phoneInput.placeholder = 'Phone (optional)';
  const emailInput = el('input', 'input'); emailInput.placeholder = 'Email (optional)';
  const typeSelect = el('select', 'input');
  [['bulk', 'Bulk supply enquiry'], ['credit', 'Credit / payment terms request']].forEach(([val, label]) => {
    const opt = el('option', null, label); opt.value = val; typeSelect.appendChild(opt);
  });
  const msgInput = el('textarea', 'input'); msgInput.placeholder = 'Tell us what you need (products, volumes, schedule)…'; msgInput.rows = 3;
  const submit = el('button', 'btn primary wide', 'Send enquiry');
  form.appendChild(nameInput); form.appendChild(companyInput); form.appendChild(phoneInput);
  form.appendChild(emailInput); form.appendChild(typeSelect); form.appendChild(msgInput); form.appendChild(submit);
  submit.addEventListener('click', async () => {
    const name = nameInput.value.trim();
    if (!name) { toast('Enter your name'); return; }
    try {
      const data = await api('/enquiries', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: name,
          company: companyInput.value.trim(),
          phone: phoneInput.value.trim(),
          email: emailInput.value.trim(),
          enquiry_type: typeSelect.value,
          message: msgInput.value.trim()
        })
      });
      form.remove();
      formWrap.appendChild(el('p', 'muted', 'Thanks! Your ' + (data.enquiry_type === 'credit' ? 'credit request' : 'enquiry') + ' has been received.'));
    } catch (e) { toast(e.message); }
  });
  formWrap.appendChild(form);
  panel.appendChild(formWrap);

  const ctaRow = el('div', 'hero-cta');
  const bulk = el('a', 'btn', '📧 Bulk enquiry');
  bulk.href = 'mailto:sales@rkmulti.com?subject=Corporate%20Bulk%20Enquiry';
  const call = el('a', 'btn outline', '📞 Talk to sales');
  call.href = 'tel:+919000000000';
  const wa = el('a', 'btn ghost', '💬 WhatsApp');
  wa.href = 'https://wa.me/919000000000';
  ctaRow.appendChild(bulk);
  ctaRow.appendChild(call);
  ctaRow.appendChild(wa);
  panel.appendChild(ctaRow);
  return panel;
}

function openProductDetail(p) {
  const panel = $('product-panel');
  panel.innerHTML = '';
  const inner = el('div', 'sheet-inner');

  const head = el('div', 'product-detail-head');
  const img = el('div', 'product-img large');
  img.textContent = businessIcon(p.business_line);
  head.appendChild(img);
  const info = el('div');
  info.appendChild(el('h2', null, p.name));
  const div = divisionById(divisionForBusinessLine(p.business_line));
  info.appendChild(el('div', 'muted', (div ? div.name : 'General') + (p.category_id ? ' · ' + categoryLabel(p.category_id) : '')));
  info.appendChild(el('div', 'product-price', priceLabel(p)));
  info.appendChild(stockBadge(p));
  head.appendChild(info);
  inner.appendChild(head);

  if (p.description) inner.appendChild(el('p', 'product-desc', p.description));

  const meta = el('div', 'product-detail-meta');
  meta.appendChild(el('div', 'muted', 'SKU: ' + (p.sku || '—')));
  if (p.unit) meta.appendChild(el('div', 'muted', 'Unit: ' + p.unit));
  inner.appendChild(meta);

  let qty = 1;
  const qtyRow = el('div', 'qty-row');
  const minus = el('button', 'btn ghost', '−');
  const plus = el('button', 'btn', '+');
  const qtyLabel = el('span', 'qty-label', '1');
  minus.addEventListener('click', () => { if (qty > 1) { qty -= 1; qtyLabel.textContent = String(qty); } });
  plus.addEventListener('click', () => { if (p.stock == null || qty < p.stock) { qty += 1; qtyLabel.textContent = String(qty); } });
  qtyRow.appendChild(el('span', 'muted', 'Quantity'));
  qtyRow.appendChild(minus);
  qtyRow.appendChild(qtyLabel);
  qtyRow.appendChild(plus);
  inner.appendChild(qtyRow);

  const purchasable = (p.stock == null || p.stock > 0) && p.price != null;
  const actions = el('div', 'product-detail-actions');
  const add = el('button', 'btn', 'Add to Cart');
  add.disabled = !purchasable;
  add.addEventListener('click', () => { addProductToCart(p, qty); panel.classList.add('hidden'); });
  const buy = el('button', 'btn primary', 'Buy Now');
  buy.disabled = !purchasable;
  buy.addEventListener('click', async () => { await addProductToCart(p, qty); panel.classList.add('hidden'); openProductCart(); });
  actions.appendChild(add);
  actions.appendChild(buy);
  inner.appendChild(actions);

  const close = el('button', 'btn ghost wide', 'Close');
  close.addEventListener('click', () => panel.classList.add('hidden'));
  inner.appendChild(close);

  panel.appendChild(inner);
  panel.classList.remove('hidden');
  panel.onclick = (e) => { if (e.target === panel) panel.classList.add('hidden'); };
}

async function ensureCart() {
  if (serverCartId) {
    try {
      const data = await api('/cart/' + encodeURIComponent(serverCartId));
      applyServerCart(data);
      return serverCartId;
    } catch (e) {
      serverCartId = null;
      try { localStorage.removeItem('rkmulti_cart_id'); } catch (err) {}
    }
  }
  const data = await api('/cart', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ customer_id: currentCustomerId() })
  });
  serverCartId = data.cart_id;
  try { localStorage.setItem('rkmulti_cart_id', serverCartId); } catch (err) {}
  applyServerCart(data);
  return serverCartId;
}

async function loadPersistedCart() {
  if (!serverCartId) { renderCartBadges(); return; }
  try {
    const data = await api('/cart/' + encodeURIComponent(serverCartId));
    applyServerCart(data);
  } catch (e) {
    serverCartId = null;
    try { localStorage.removeItem('rkmulti_cart_id'); } catch (err) {}
    renderCartBadges();
  }
}

function applyServerCart(data) {
  productCart = (data.items || []).map((it) => ({
    item_id: it.item_id,
    product_id: it.product_id,
    name: it.name || it.product_id,
    price: Number(it.rate),
    unit: it.unit || 'piece',
    quantity: Number(it.quantity)
  }));
  renderCartBadges();
  refreshProductCartUI();
}

async function addProductToCart(product, qty) {
  qty = Math.max(1, qty || 1);
  try {
    const cartId = await ensureCart();
    const data = await api('/cart/' + encodeURIComponent(cartId) + '/items', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        product_id: product.product_id,
        name: product.name,
        quantity: String(qty),
        rate: String(product.price),
        unit: product.unit || 'piece'
      })
    });
    applyServerCart(data);
    toast('Added ' + product.name);
  } catch (e) {
    toast(e.message);
  }
}

async function updateCartItemQuantity(item, quantity) {
  if (quantity <= 0) { await removeCartItem(item); return; }
  try {
    const data = await api('/cart/' + encodeURIComponent(serverCartId) + '/items/' + encodeURIComponent(item.item_id), {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ quantity: String(quantity) })
    });
    applyServerCart(data);
    openProductCart();
  } catch (e) {
    toast(e.message);
  }
}

async function removeCartItem(item) {
  try {
    const data = await api('/cart/' + encodeURIComponent(serverCartId) + '/items/' + encodeURIComponent(item.item_id), { method: 'DELETE' });
    applyServerCart(data);
    openProductCart();
  } catch (e) {
    toast(e.message);
  }
}

async function loadAddresses() {
  try {
    const data = await api('/addresses?customer_id=' + encodeURIComponent(currentCustomerId()));
    addresses = data.items || [];
    if (!addresses.length) {
      selectedAddressId = null;
    } else if (!addresses.some((a) => a.address_id === selectedAddressId)) {
      const def = addresses.find((a) => a.is_default) || addresses[0];
      selectedAddressId = def.address_id;
    }
  } catch (e) {
    addresses = [];
  }
}

async function openProductCart() {
  try {
    await ensureCart();
  } catch (e) {
    toast(e.message);
  }
  await loadAddresses();
  renderProductCartSheet();
}

function renderProductCartSheet() {
  const panel = $('product-cart-panel');
  panel.innerHTML = '';
  const inner = el('div', 'sheet-inner');
  inner.appendChild(el('h2', null, 'Your cart'));

  if (productCart.length === 0) {
    inner.appendChild(el('p', 'muted', 'Your cart is empty.'));
    const browse = el('button', 'btn wide', 'Browse products');
    browse.addEventListener('click', () => { panel.classList.add('hidden'); setView('divisions'); });
    inner.appendChild(browse);
    const close = el('button', 'btn ghost wide', 'Close');
    close.addEventListener('click', () => panel.classList.add('hidden'));
    inner.appendChild(close);
    panel.appendChild(inner);
    panel.classList.remove('hidden');
    panel.onclick = (e) => { if (e.target === panel) panel.classList.add('hidden'); };
    return;
  }

  productCart.forEach((c) => {
    const row = el('div', 'cart-line');
    const info = el('div', 'cart-line-info');
    info.appendChild(el('div', null, c.name));
    info.appendChild(el('div', 'muted', inr(c.price) + (c.unit && c.unit !== 'piece' ? ' / ' + c.unit : '') + ' each'));
    row.appendChild(info);
    const qtyWrap = el('div', 'qty-wrap');
    const minus = el('button', 'btn ghost small', '−');
    const plus = el('button', 'btn small', '+');
    const label = el('span', 'qty-label', String(c.quantity));
    minus.addEventListener('click', () => updateCartItemQuantity(c, c.quantity - 1));
    plus.addEventListener('click', () => updateCartItemQuantity(c, c.quantity + 1));
    const remove = el('button', 'btn ghost small', 'Remove');
    remove.addEventListener('click', () => removeCartItem(c));
    qtyWrap.appendChild(minus); qtyWrap.appendChild(label); qtyWrap.appendChild(plus);
    row.appendChild(qtyWrap);
    row.appendChild(remove);
    inner.appendChild(row);
  });

  const total = el('div', 'row order-total');
  total.appendChild(el('span', null, 'Total'));
  total.appendChild(el('span', 'price', inr(productCartTotal())));
  inner.appendChild(total);

  inner.appendChild(renderAddressSection());

  inner.appendChild(el('h3', 'pay-title', 'Payment method'));
  const payWrap = el('div', 'pay-options');
  const cod = el('button', 'pay-option' + (paymentMethod === 'cod' ? ' active' : ''), 'Cash on Delivery');
  const upi = el('button', 'pay-option' + (paymentMethod === 'upi' ? ' active' : ''), 'UPI');
  const rzp = el('button', 'pay-option' + (paymentMethod === 'razorpay' ? ' active' : ''), 'Pay Online');
  payWrap.appendChild(cod);
  payWrap.appendChild(upi);
  payWrap.appendChild(rzp);
  inner.appendChild(payWrap);
  cod.addEventListener('click', () => { paymentMethod = 'cod'; cod.classList.add('active'); upi.classList.remove('active'); rzp.classList.remove('active'); });
  upi.addEventListener('click', () => { paymentMethod = 'upi'; upi.classList.add('active'); cod.classList.remove('active'); rzp.classList.remove('active'); });
  rzp.addEventListener('click', () => { paymentMethod = 'razorpay'; rzp.classList.add('active'); cod.classList.remove('active'); upi.classList.remove('active'); });

  const place = el('button', 'btn primary wide', 'Place Order');
  place.addEventListener('click', () => placeProductOrder());
  inner.appendChild(place);

  const close = el('button', 'btn ghost wide', 'Close');
  close.addEventListener('click', () => panel.classList.add('hidden'));
  inner.appendChild(close);

  panel.appendChild(inner);
  panel.classList.remove('hidden');
  panel.onclick = (e) => { if (e.target === panel) panel.classList.add('hidden'); };
}

function renderAddressSection() {
  const section = el('div', 'address-section');
  section.appendChild(el('h3', 'pay-title', 'Delivery address'));

  if (addresses.length) {
    const list = el('div', 'address-list');
    addresses.forEach((a) => {
      const opt = el('label', 'address-option' + (selectedAddressId === a.address_id ? ' active' : ''));
      const radio = el('input', 'address-radio');
      radio.type = 'radio';
      radio.name = 'delivery-address';
      radio.value = a.address_id;
      radio.checked = selectedAddressId === a.address_id;
      radio.addEventListener('change', () => { selectedAddressId = a.address_id; renderProductCartSheet(); });
      const label = el('span', 'address-text');
      label.textContent = [a.line1, a.city, a.state, a.pincode].filter(Boolean).join(', ');
      if (a.is_default) label.appendChild(el('span', 'badge open', 'Default'));
      opt.appendChild(radio);
      opt.appendChild(label);
      list.appendChild(opt);
    });
    section.appendChild(list);
  } else {
    section.appendChild(el('p', 'muted', 'No saved address yet — add one below.'));
  }

  const toggle = el('button', 'btn outline wide', '＋ Add new address');
  toggle.addEventListener('click', () => renderAddressForm(section));
  section.appendChild(toggle);
  return section;
}

function renderAddressForm(section) {
  section.querySelectorAll('.address-form').forEach((n) => n.remove());
  const form = el('div', 'address-form');
  const line1 = el('input', 'input'); line1.placeholder = 'Address line 1 *';
  const line2 = el('input', 'input'); line2.placeholder = 'Address line 2 (optional)';
  const city = el('input', 'input'); city.placeholder = 'City';
  const state = el('input', 'input'); state.placeholder = 'State';
  const pincode = el('input', 'input'); pincode.placeholder = 'Pincode (6 digits)';
  const makeDefault = el('label', 'muted');
  const chk = el('input'); chk.type = 'checkbox';
  makeDefault.appendChild(chk);
  makeDefault.appendChild(document.createTextNode(' Set as default'));
  const save = el('button', 'btn primary wide', 'Save address');
  form.appendChild(line1); form.appendChild(line2); form.appendChild(city);
  form.appendChild(state); form.appendChild(pincode); form.appendChild(makeDefault); form.appendChild(save);
  save.addEventListener('click', async () => {
    const l1 = line1.value.trim();
    if (!l1) { toast('Enter address line 1'); return; }
    try {
      const addr = await api('/addresses', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          customer_id: currentCustomerId(),
          line1: l1,
          line2: line2.value.trim(),
          city: city.value.trim(),
          state: state.value.trim(),
          pincode: pincode.value.trim(),
          is_default: chk.checked || addresses.length === 0
        })
      });
      addresses.push(addr);
      selectedAddressId = addr.address_id;
      toast('Address saved');
      renderProductCartSheet();
    } catch (e) { toast(e.message); }
  });
  section.appendChild(form);
}

function clearLocalCart() {
  if (serverCartId) {
    try { api('/cart/' + encodeURIComponent(serverCartId), { method: 'DELETE' }); } catch (e) {}
  }
  serverCartId = null;
  try { localStorage.removeItem('rkmulti_cart_id'); } catch (e) {}
  productCart = [];
  selectedAddressId = null;
  renderCartBadges();
  refreshProductCartUI();
}

async function completeRazorpayPayment(order) {
  const rz = await api('/payments/razorpay/order', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ order_id: order.order_id })
  });
  if (rz.mock) {
    const verified = await api('/payments/razorpay/verify', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        order_id: order.order_id,
        razorpay_order_id: rz.razorpay_order_id,
        razorpay_payment_id: 'pay_mock_' + String(order.order_id).slice(0, 8),
        razorpay_signature: 'mock-signature'
      })
    });
    if (!verified.verified) { toast('Payment verification failed'); return; }
    clearLocalCart();
    $('product-cart-panel').classList.add('hidden');
    toast('Paid online · Order #' + String(order.order_id).slice(0, 8) + ' placed!');
    setView('orders');
  } else {
    toast('Opening Razorpay checkout…');
  }
}

async function placeProductOrder() {
  if (productCart.length === 0) { toast('Your cart is empty'); return; }
  if (!selectedAddressId) { toast('Please select or add a delivery address'); return; }
  const items = productCart.map((c) => ({ product_id: c.product_id, name: c.name, quantity: String(c.quantity), rate: String(c.price), unit: c.unit || 'piece' }));
  try {
    const order = await api('/orders', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ customer_id: currentCustomerId(), items: items, payment_method: paymentMethod, address_id: selectedAddressId })
    });
    if (paymentMethod === 'razorpay') { await completeRazorpayPayment(order); return; }
    clearLocalCart();
    $('product-cart-panel').classList.add('hidden');
    toast('Order #' + String(order.order_id).slice(0, 8) + ' placed!');
    setView('orders');
  } catch (e) { toast(e.message); }
}

/* ================= ABOUT US ================= */

function renderAbout() {
  const box = $('view-about');
  box.innerHTML = '';

  const hero = el('section', 'about-hero');
  hero.appendChild(el('h1', null, 'Rathnakrishna Multi Pvt Ltd'));
  hero.appendChild(el('p', 'muted', 'rkmulti.com'));
  box.appendChild(hero);

  box.appendChild(el('h2', 'section-title', 'Who we are'));
  const overview = el('p', 'about-text');
  overview.textContent = 'Rathnakrishna Multi Pvt Ltd is a diversified multi-division company operating across agriculture, food processing, retail and corporate trading. From farm-fresh produce to processed foods and everyday grocery, we bring the full supply chain under one roof — so customers get better quality, fresher goods and fairer prices.';
  box.appendChild(overview);

  box.appendChild(el('h2', 'section-title', 'Our mission'));
  box.appendChild(el('div', 'mission', 'To deliver fresh, safe and affordable everyday essentials — from farm produce to processed foods and retail grocery — through a single, reliable platform.'));

  box.appendChild(el('h2', 'section-title', 'Our divisions'));
  const grid = el('div', 'about-grid');
  DIVISIONS.forEach((d) => {
    const card = el('div', 'card about-division');
    const head = el('div', 'division-head');
    head.appendChild(el('span', 'division-icon', d.icon));
    head.appendChild(el('h3', 'division-name', d.name));
    card.appendChild(head);
    card.appendChild(el('div', 'division-tagline', d.tagline));
    card.appendChild(el('p', 'division-desc', d.description));
    grid.appendChild(card);
  });
  box.appendChild(grid);

  box.appendChild(el('h2', 'section-title', 'Contact & bulk enquiries'));
  const contact = el('div', 'contact-ctas');
  const bulk = el('a', 'btn cta-btn', '📧 Bulk enquiry');
  bulk.href = 'mailto:sales@rkmulti.com?subject=Bulk%20Enquiry';
  const call = el('a', 'btn outline cta-btn', '📞 Call us');
  call.href = 'tel:+919000000000';
  const wa = el('a', 'btn ghost cta-btn', '💬 WhatsApp');
  wa.href = 'https://wa.me/919000000000';
  contact.appendChild(bulk);
  contact.appendChild(call);
  contact.appendChild(wa);
  box.appendChild(contact);
  box.appendChild(el('p', 'muted', 'Email: sales@rkmulti.com · Phone: +91 90000 00000'));
}

/* ================= SEARCH ================= */

async function renderSearch(query) {
  const box = $('search-results');
  setLoading(box, 'Searching…');
  try {
    const q = (query || '').trim().toLowerCase();
    const [prodRes, restRes] = await Promise.all([
      api('/products' + (q ? '?q=' + encodeURIComponent(q) : '')),
      api('/restaurants')
    ]);
    box.innerHTML = '';
    box.appendChild(el('h2', 'section-title', q ? 'Results for "' + query + '"' : 'All products'));
    const products = prodRes.items || [];
    const restaurants = (restRes.items || []).filter((r) => !q || r.name.toLowerCase().indexOf(q) !== -1);

    if (products.length) {
      box.appendChild(el('h3', 'section-title', 'Products'));
      const pgrid = el('div', 'product-grid');
      products.forEach((p) => pgrid.appendChild(productCard(p)));
      box.appendChild(pgrid);
    }
    if (restaurants.length) {
      box.appendChild(el('h3', 'section-title', 'Kitchens'));
      const grid = el('div', 'grid');
      restaurants.forEach((r) => grid.appendChild(restaurantCard(r)));
      box.appendChild(grid);
    }
    if (!products.length && !restaurants.length) {
      box.appendChild(el('p', 'muted', 'No matches. Try "tomato", "rice", "water" or "dosa".'));
    }
  } catch (e) {
    errorBox(box, 'Search failed: ' + e.message, () => renderSearch(query));
  }
}

/* ================= SHOP / CUSTOMER ================= */

async function refreshCustomer() {
  await loadRestaurants();
  if (currentRestaurant && !tracking) await loadMenu(currentRestaurant.restaurant_id);
  renderCartBar();
}

async function loadRestaurants() {
  const box = $('customer-restaurants');
  setLoading(box, 'Loading restaurants…');
  try {
    const data = await api('/restaurants');
    box.innerHTML = '';
    box.appendChild(el('h2', null, 'Restaurants'));
    const grid = el('div', 'grid');
    const items = data.items || [];
    if (!items.length) {
      grid.appendChild(el('p', 'muted', 'No restaurants yet — check back soon.'));
      const refresh = el('button', 'btn small', 'Refresh');
      refresh.addEventListener('click', loadRestaurants);
      grid.appendChild(refresh);
    }
    items.forEach((r) => {
      const card = el('div', 'card');
      const head = el('div', 'card-head');
      head.appendChild(el('h3', null, r.name));
      head.appendChild(el('span', 'badge ' + (r.is_open ? 'open' : 'closed'), r.is_open ? 'Open' : 'Closed'));
      card.appendChild(head);
      if (r.area) card.appendChild(el('div', 'prep', r.area));
      card.appendChild(el('div', 'prep', 'Prep time ~ ' + r.prep_time_mins + ' min'));
      card.addEventListener('click', () => { currentRestaurant = r; vegFilter = 'all'; loadMenu(r.restaurant_id); });
      grid.appendChild(card);
    });
    box.appendChild(grid);
  } catch (e) {
    errorBox(box, 'Could not load restaurants: ' + e.message, loadRestaurants);
  }
}

async function loadMenu(restaurantId) {
  const box = $('customer-menu');
  setLoading(box, 'Loading menu…');
  try {
    const menu = await api('/restaurants/' + restaurantId + '/menu');
    box.innerHTML = '';
    box.classList.remove('hidden');

    const back = el('button', 'back', '← All restaurants');
    back.addEventListener('click', () => { currentRestaurant = null; box.classList.add('hidden'); loadRestaurants(); renderCartBar(); });
    box.appendChild(back);
    box.appendChild(el('h2', null, currentRestaurant ? currentRestaurant.name : 'Menu'));

    const bar = el('div', 'filter-bar');
    [['all', 'All'], ['veg', 'Veg'], ['nonveg', 'Non-Veg']].forEach(([val, label]) => {
      const chip = el('button', 'chip' + (vegFilter === val ? ' active' : ''), label);
      chip.addEventListener('click', () => { vegFilter = val; loadMenu(restaurantId); });
      bar.appendChild(chip);
    });
    box.appendChild(bar);

    const menuItems = menu.items || [];
    const items = menuItems.filter((i) => vegFilter === 'all' || (vegFilter === 'veg' ? i.is_veg : !i.is_veg));
    const grid = el('div', 'grid');
    if (!menuItems.length) grid.appendChild(el('p', 'muted', 'This restaurant has no menu items yet.'));
    else if (!items.length) grid.appendChild(el('p', 'muted', 'No ' + (vegFilter === 'veg' ? 'veg' : 'non-veg') + ' items in this category.'));
    items.forEach((item) => {
      const card = el('div', 'card menu-item');
      const head = el('div', 'card-head');
      head.appendChild(el('h3', null, item.name));
      head.appendChild(vegBadge(item.is_veg));
      card.appendChild(head);
      if (item.category) card.appendChild(el('div', 'prep', item.category));
      const row = el('div', 'row');
      row.appendChild(el('span', 'price', inr(item.price)));
      const btn = el('button', 'btn small', item.is_available ? 'Add' : 'Out');
      btn.disabled = !item.is_available;
      btn.addEventListener('click', () => { addToCart(item); });
      row.appendChild(btn);
      card.appendChild(row);
      grid.appendChild(card);
    });
    box.appendChild(grid);
  } catch (e) {
    errorBox(box, 'Could not load menu: ' + e.message, () => loadMenu(restaurantId));
  }
}

function addToCart(item) {
  const existing = cart.find((c) => c.menu_item_id === item.item_id);
  if (existing) existing.quantity += 1;
  else cart.push({ menu_item_id: item.item_id, name: item.name, price: item.price, quantity: 1 });
  renderCartBar();
  toast('Added ' + item.name);
}

function renderCartBar() {
  renderCartBadges();
  const bar = $('cart');
  if (currentView !== 'shop' || !currentRestaurant || tracking || cart.length === 0) { bar.classList.add('hidden'); return; }
  bar.classList.remove('hidden');
  $('cart-count').textContent = cartCount() + (cartCount() === 1 ? ' item' : ' items');
  $('cart-total').textContent = inr(cartTotal());
}

function openCart() {
  const panel = $('cart-panel');
  panel.innerHTML = '';
  const inner = el('div', 'sheet-inner');
  inner.appendChild(el('h2', null, 'Your order'));
  cart.forEach((c) => {
    const row = el('div', 'row');
    const info = el('div');
    info.appendChild(el('div', null, c.name));
    info.appendChild(el('div', 'muted', inr(c.price) + ' each'));
    row.appendChild(info);
    const qty = el('div', 'row');
    const minus = el('button', 'btn ghost small', '−');
    const plus = el('button', 'btn small', '+');
    const label = el('span', null, String(c.quantity));
    minus.addEventListener('click', () => { c.quantity -= 1; if (c.quantity <= 0) cart = cart.filter((x) => x !== c); renderCartBar(); openCart(); });
    plus.addEventListener('click', () => { c.quantity += 1; renderCartBar(); openCart(); });
    qty.appendChild(minus); qty.appendChild(label); qty.appendChild(plus);
    row.appendChild(qty);
    inner.appendChild(row);
  });
  inner.appendChild(el('h3', 'pay-title', 'Payment method'));
  const payWrap = el('div', 'pay-options');
  const cod = el('button', 'pay-option' + (paymentMethod === 'cod' ? ' active' : ''), 'Cash on Delivery');
  const upi = el('button', 'pay-option' + (paymentMethod === 'upi' ? ' active' : ''), 'UPI');
  payWrap.appendChild(cod);
  payWrap.appendChild(upi);
  inner.appendChild(payWrap);

  const upiInfo = el('div', 'upi-info' + (paymentMethod === 'upi' ? '' : ' hidden'));
  upiInfo.appendChild(el('div', 'muted', 'Pay to UPI ID'));
  upiInfo.appendChild(el('div', 'upi-id', UPI_ID));
  upiInfo.appendChild(el('div', 'muted', 'Payment reference & status are assigned when you place the order.'));
  inner.appendChild(upiInfo);

  cod.addEventListener('click', () => { paymentMethod = 'cod'; cod.classList.add('active'); upi.classList.remove('active'); upiInfo.classList.add('hidden'); });
  upi.addEventListener('click', () => { paymentMethod = 'upi'; upi.classList.add('active'); cod.classList.remove('active'); upiInfo.classList.remove('hidden'); });

  const place = el('button', 'btn primary wide', 'Place Order');
  place.addEventListener('click', () => placeOrder());
  inner.appendChild(place);
  panel.appendChild(inner);
  panel.classList.remove('hidden');
  panel.onclick = (e) => { if (e.target === panel) panel.classList.add('hidden'); };
}

const cartToggle = $('cart-toggle');
if (cartToggle) cartToggle.addEventListener('click', openCart);

async function placeOrder() {
  const restaurantId = currentRestaurant.restaurant_id;
  const kotItems = cart.map((c) => ({ menu_item_id: c.menu_item_id, name: c.name, quantity: String(c.quantity), price: String(c.price) }));
  const orderItems = cart.map((c) => ({ product_id: c.menu_item_id, name: c.name, quantity: String(c.quantity), rate: String(c.price), unit: 'piece' }));
  try {
    const order = await api('/orders', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ customer_id: currentCustomerId(), items: orderItems, payment_method: paymentMethod, restaurant_id: restaurantId })
    });
    const kot = await api('/restaurants/' + restaurantId + '/kot', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ items: kotItems })
    });
    cart = [];
    tracking = true;
    renderCartBar();
    $('cart-panel').classList.add('hidden');
    $('customer-menu').classList.add('hidden');
    $('customer-restaurants').classList.add('hidden');
    toast('Order placed! Track it live below.');
    startTracker(restaurantId, kot.kot_id, order);
  } catch (e) { toast(e.message); }
}

function startTracker(restaurantId, kotId, order) {
  clearInterval(trackerTimer);
  const box = $('customer-tracker');
  box.classList.remove('hidden');
  const poll = async () => {
    try {
      const kot = await api('/restaurants/' + restaurantId + '/kot/' + kotId);
      renderTracker(box, kot, order);
      if (kot.status === 'delivered') clearInterval(trackerTimer);
    } catch (e) {}
  };
  poll();
  trackerTimer = setInterval(poll, 2000);
}

function renderTracker(box, kot, order) {
  box.innerHTML = '';
  box.appendChild(el('h2', null, 'Order status'));
  box.appendChild(el('div', 'muted', 'Order #' + kot.kot_id.slice(0, 8)));
  if (order) {
    const pay = el('div', 'pay-line');
    pay.appendChild(el('span', 'badge ' + (order.payment_method === 'upi' ? 'open' : 'closed'), order.payment_method === 'upi' ? 'UPI' : 'COD'));
    pay.appendChild(el('span', 'muted', order.payment_method === 'upi'
      ? ('UPI ' + UPI_ID + ' · Ref ' + (order.payment_reference || 'pending'))
      : 'Pay on delivery'));
    box.appendChild(pay);
  }
  const stepper = el('div', 'stepper');
  const idx = STAGES.indexOf(kot.status);
  STAGES.forEach((s, i) => {
    const step = el('div', 'step', STAGE_LABELS[s]);
    if (i < idx) step.classList.add('done');
    if (i === idx) step.classList.add('current');
    stepper.appendChild(step);
  });
  box.appendChild(stepper);
  (kot.items || []).forEach((it) => {
    const row = el('div', 'card kot row');
    const info = el('div');
    info.appendChild(el('div', null, it.name));
    info.appendChild(el('div', 'muted', it.quantity + ' × ' + inr(it.price)));
    row.appendChild(info);
    row.appendChild(el('span', 'price', inr(it.amount)));
    box.appendChild(row);
  });
  const actions = el('div', 'actions');
  const history = el('button', 'btn outline', 'Order History');
  history.addEventListener('click', () => { setView('orders'); });
  actions.appendChild(history);
  const newOrder = el('button', 'btn', 'Order again');
  newOrder.addEventListener('click', () => {
    clearInterval(trackerTimer);
    tracking = false;
    currentRestaurant = null;
    box.classList.add('hidden');
    $('customer-restaurants').classList.remove('hidden');
    loadRestaurants();
    renderCartBar();
  });
  actions.appendChild(newOrder);
  box.appendChild(actions);
}

/* ================= ORDER HISTORY ================= */

async function loadOrderHistory() {
  const box = $('order-history');
  try {
    const data = await api('/orders?customer_id=' + encodeURIComponent(currentCustomerId()));
    ordersFailures = 0;
    box.innerHTML = '';
    const head = el('div', 'row');
    head.appendChild(el('h2', null, 'Order History'));
    const refresh = el('button', 'btn small', 'Refresh');
    refresh.addEventListener('click', loadOrderHistory);
    head.appendChild(refresh);
    box.appendChild(head);
    const items = data.items || [];
    if (!items.length) box.appendChild(el('p', 'muted', 'No orders yet.'));
    items.forEach((o) => box.appendChild(renderOrderCard(o)));
  } catch (e) {
    ordersFailures += 1;
    errorBox(box, 'Could not load orders: ' + e.message, () => { ordersFailures = 0; loadOrderHistory(); });
    if (ordersFailures >= 3) stopOrdersPolling();
  }
}

function renderOrderCard(o) {
  const card = el('div', 'card order-card');
  const head = el('div', 'card-head');
  const left = el('div');
  left.appendChild(el('h3', null, '#' + o.order_id.slice(0, 8)));
  left.appendChild(el('div', 'muted', new Date(o.created_at * 1000).toLocaleString()));
  head.appendChild(left);
  head.appendChild(payBadge(o.payment_method, o.payment_status));
  card.appendChild(head);

  card.appendChild(el('div', 'badge stage', STAGE_LABELS[o.status] || o.status.toUpperCase()));

  if (o.delivery_address_text) {
    card.appendChild(el('div', 'muted', '📍 ' + o.delivery_address_text));
  }

  (o.items || []).forEach((it) => {
    const row = el('div', 'row');
    const info = el('div');
    info.appendChild(el('div', null, it.name || it.product_id));
    info.appendChild(el('div', 'muted', it.quantity + ' × ' + inr(it.rate)));
    row.appendChild(info);
    row.appendChild(el('span', null, inr(it.amount)));
    card.appendChild(row);
  });

  const foot = el('div', 'row order-total');
  foot.appendChild(el('span', null, 'Total'));
  foot.appendChild(el('span', 'price', inr(o.total)));
  card.appendChild(foot);
  return card;
}

function payBadge(method, status) {
  const label = method === 'upi' ? 'UPI' : (method === 'cod' ? 'COD' : method.toUpperCase());
  const cls = status === 'success' ? 'open' : (status === 'failed' ? 'closed' : 'unavailable');
  return el('span', 'badge ' + cls, label + (status !== 'pending' ? ' · ' + status : ''));
}

function startOrdersPolling() {
  stopOrdersPolling();
  ordersTimer = setInterval(() => { if (currentView === 'orders') loadOrderHistory(); }, 3000);
}

function stopOrdersPolling() {
  if (ordersTimer) clearInterval(ordersTimer);
  ordersTimer = null;
}

/* ================= KITCHEN / VENDOR ================= */

async function refreshKitchen() {
  await loadKitchenRestaurants();
  if (currentKitchenRestaurant) {
    await loadKots(currentKitchenRestaurant.restaurant_id);
    await loadKitchenMenu(currentKitchenRestaurant.restaurant_id);
  }
}

async function loadKitchenRestaurants() {
  const box = $('kitchen-selector');
  setLoading(box, 'Loading restaurants…');
  try {
    const data = await api('/restaurants');
    box.innerHTML = '';
    box.appendChild(el('h2', null, 'Kitchen — select restaurant'));
    const bar = el('div', 'filter-bar');
    (data.items || []).forEach((r) => {
      const active = currentKitchenRestaurant && currentKitchenRestaurant.restaurant_id === r.restaurant_id;
      const chip = el('button', 'chip' + (active ? ' active' : ''), r.name);
      chip.addEventListener('click', () => { currentKitchenRestaurant = r; refreshKitchen(); });
      bar.appendChild(chip);
    });
    box.appendChild(bar);
  } catch (e) {
    errorBox(box, 'Could not load restaurants: ' + e.message, loadKitchenRestaurants);
  }
}

async function loadKots(restaurantId) {
  const box = $('kitchen-kots');
  setLoading(box, 'Loading kitchen queue…');
  try {
    const data = await api('/restaurants/' + restaurantId + '/kot');
    box.innerHTML = '';
    box.appendChild(el('h2', null, 'Kitchen Order Queue (KOT)'));

    const toggleBtn = el('button', 'btn ' + (currentKitchenRestaurant.is_open ? 'danger' : 'primary') + ' wide',
      currentKitchenRestaurant.is_open ? 'Close restaurant' : 'Open restaurant');
    toggleBtn.addEventListener('click', async () => {
      try {
        const updated = await api('/restaurants/' + restaurantId + '/toggle', { method: 'POST' });
        currentKitchenRestaurant.is_open = updated.is_open;
        toast(updated.is_open ? 'Restaurant is now open' : 'Restaurant is now closed');
        refreshKitchen();
      } catch (e) { toast(e.message); }
    });
    box.appendChild(toggleBtn);

    const kots = data.items || [];
    if (!kots.length) box.appendChild(el('p', 'muted', 'No active orders right now.'));
    kots.forEach((kot) => {
      const card = el('div', 'card kot');
      const head = el('div', 'card-head');
      head.appendChild(el('h3', null, '#' + kot.kot_id.slice(0, 8)));
      head.appendChild(el('span', 'badge open', STAGE_LABELS[kot.status] || kot.status));
      card.appendChild(head);
      (kot.items || []).forEach((it) => card.appendChild(el('div', 'muted', it.quantity + ' × ' + it.name)));
      const next = STAGES[STAGES.indexOf(kot.status) + 1];
      if (next) {
        const adv = el('button', 'btn small', 'Advance → ' + STAGE_LABELS[next]);
        adv.addEventListener('click', async () => {
          try {
            await api('/restaurants/' + restaurantId + '/kot/' + kot.kot_id + '/advance', { method: 'POST' });
            toast('Order advanced to ' + STAGE_LABELS[next]);
            loadKots(restaurantId);
          } catch (e) { toast(e.message); }
        });
        card.appendChild(adv);
      }
      box.appendChild(card);
    });
  } catch (e) {
    errorBox(box, 'Could not load kitchen queue: ' + e.message, () => loadKots(restaurantId));
  }
}

async function loadKitchenMenu(restaurantId) {
  const box = $('kitchen-menu');
  setLoading(box, 'Loading menu…');
  try {
    const menu = await api('/restaurants/' + restaurantId + '/menu');
    box.innerHTML = '';
    box.appendChild(el('h2', null, 'Menu availability'));
    const menuItems = menu.items || [];
    if (!menuItems.length) box.appendChild(el('p', 'muted', 'No menu items yet.'));
    menuItems.forEach((item) => {
      const row = el('div', 'card row');
      const info = el('div');
      info.appendChild(el('div', null, item.name));
      info.appendChild(el('div', 'muted', inr(item.price)));
      row.appendChild(info);
      const btn = el('button', 'btn small ' + (item.is_available ? 'ghost' : 'primary'), item.is_available ? 'Available' : 'Unavailable');
      btn.addEventListener('click', async () => {
        try {
          const updated = await api('/restaurants/' + restaurantId + '/menu/' + item.item_id + '/toggle', { method: 'POST' });
          toast(updated.is_available ? item.name + ' available' : item.name + ' unavailable');
          loadKitchenMenu(restaurantId);
        } catch (e) { toast(e.message); }
      });
      row.appendChild(btn);
      box.appendChild(row);
    });
  } catch (e) {
    errorBox(box, 'Could not load menu: ' + e.message, () => loadKitchenMenu(restaurantId));
  }
}

/* ================= ADMIN / SELLER PANEL ================= */

function refreshAdmin() {
  renderAdminPanel();
}

function renderAdminPanel() {
  const box = $('admin-panel');
  box.innerHTML = '';
  box.appendChild(el('h2', 'section-title', 'Admin / Seller Panel'));

  const tabs = el('div', 'filter-bar');
  [['products', 'Products & Stock'], ['orders', 'Orders'], ['enquiries', 'B2B Enquiries']].forEach(([id, label]) => {
    const chip = el('button', 'chip' + (adminTab === id ? ' active' : ''), label);
    chip.addEventListener('click', () => { adminTab = id; renderAdminPanel(); });
    tabs.appendChild(chip);
  });
  box.appendChild(tabs);

  const content = el('div', 'admin-content');
  box.appendChild(content);
  if (adminTab === 'products') loadAdminProducts(content);
  else if (adminTab === 'orders') loadAdminOrders(content);
  else loadAdminEnquiries(content);
}

async function loadAdminProducts(box) {
  setLoading(box, 'Loading products…');
  try {
    const data = await api('/products');
    box.innerHTML = '';
    const items = data.items || [];
    if (!items.length) { box.appendChild(el('p', 'muted', 'No products yet.')); return; }
    items.forEach((p) => {
      const row = el('div', 'card admin-row');
      const info = el('div', 'admin-row-info');
      info.appendChild(el('div', null, p.name));
      info.appendChild(el('div', 'muted', (p.sku || '—') + ' · ₹' + (p.price == null ? '—' : p.price) + ' · stock ' + (p.stock == null ? '—' : p.stock)));
      row.appendChild(info);

      const controls = el('div', 'qty-wrap');
      const minus = el('button', 'btn ghost small', '−');
      const plus = el('button', 'btn small', '+');
      const stockLabel = el('span', 'qty-label', String(p.stock == null ? 0 : p.stock));
      minus.addEventListener('click', () => adminSetStock(p, (p.stock || 0) - 1));
      plus.addEventListener('click', () => adminSetStock(p, (p.stock || 0) + 1));
      controls.appendChild(minus); controls.appendChild(stockLabel); controls.appendChild(plus);
      row.appendChild(controls);

      const priceInput = el('input', 'input admin-price');
      priceInput.type = 'number'; priceInput.step = '0.01'; priceInput.value = p.price == null ? '' : p.price;
      priceInput.addEventListener('change', () => adminSetPrice(p, priceInput.value));
      row.appendChild(priceInput);

      const toggle = el('button', 'btn ghost small', p.is_active ? 'Active' : 'Inactive');
      toggle.addEventListener('click', () => adminToggleActive(p));
      row.appendChild(toggle);

      box.appendChild(row);
    });
  } catch (e) {
    errorBox(box, 'Could not load products: ' + e.message, () => loadAdminProducts(box));
  }
}

async function adminSetStock(p, stock) {
  if (stock < 0) stock = 0;
  try {
    await adminApi('/products/' + encodeURIComponent(p.product_id), {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ stock: stock })
    });
    p.stock = stock;
    toast(p.name + ' stock → ' + stock);
  } catch (e) { toast(e.message); }
}

async function adminSetPrice(p, price) {
  try {
    await adminApi('/products/' + encodeURIComponent(p.product_id), {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ price: price })
    });
    p.price = price;
    toast(p.name + ' price updated');
  } catch (e) { toast(e.message); }
}

async function adminToggleActive(p) {
  try {
    await adminApi('/products/' + encodeURIComponent(p.product_id), {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ is_active: !p.is_active })
    });
    p.is_active = !p.is_active;
    toast(p.name + (p.is_active ? ' active' : ' inactive'));
  } catch (e) { toast(e.message); }
}

async function loadAdminOrders(box) {
  setLoading(box, 'Loading orders…');
  try {
    const data = await adminApi('/admin/orders');
    box.innerHTML = '';
    const items = data.items || [];
    if (!items.length) { box.appendChild(el('p', 'muted', 'No orders yet.')); return; }
    const statuses = ['draft', 'confirmed', 'processing', 'ready', 'out_for_delivery', 'delivered', 'cancelled'];
    const labels = { draft: 'Draft', confirmed: 'Confirmed', processing: 'Processing', ready: 'Ready', out_for_delivery: 'Out for Delivery', delivered: 'Delivered', cancelled: 'Cancelled' };
    items.forEach((o) => {
      const card = el('div', 'card admin-order');
      const head = el('div', 'card-head');
      head.appendChild(el('h3', null, '#' + String(o.order_id).slice(0, 8) + ' · ' + o.customer_id));
      head.appendChild(el('span', 'badge stage', labels[o.status] || o.status.toUpperCase()));
      card.appendChild(head);
      card.appendChild(el('div', 'muted', '₹' + o.total + ' · ' + o.payment_method + ' / ' + o.payment_status));
      if (o.delivery_address_text) card.appendChild(el('div', 'muted', '📍 ' + o.delivery_address_text));
      const select = el('select', 'input');
      statuses.forEach((s) => {
        const opt = el('option', null, labels[s]);
        opt.value = s;
        if (s === o.status) opt.selected = true;
        select.appendChild(opt);
      });
      select.addEventListener('change', async () => {
        try {
          await adminApi('/orders/' + encodeURIComponent(o.order_id) + '/status', {
            method: 'PATCH',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ status: select.value })
          });
          o.status = select.value;
          toast('Order #' + String(o.order_id).slice(0, 8) + ' → ' + labels[select.value]);
        } catch (e) { toast(e.message); }
      });
      card.appendChild(select);
      box.appendChild(card);
    });
  } catch (e) {
    errorBox(box, 'Could not load orders: ' + e.message, () => loadAdminOrders(box));
  }
}

async function loadAdminEnquiries(box) {
  setLoading(box, 'Loading enquiries…');
  try {
    const data = await adminApi('/admin/enquiries');
    box.innerHTML = '';
    const items = data.items || [];
    if (!items.length) { box.appendChild(el('p', 'muted', 'No B2B enquiries yet.')); return; }
    items.forEach((enq) => {
      const card = el('div', 'card admin-enquiry');
      const head = el('div', 'card-head');
      head.appendChild(el('h3', null, enq.name + (enq.company ? ' · ' + enq.company : '')));
      head.appendChild(el('span', 'badge stage', enq.status.toUpperCase()));
      card.appendChild(head);
      card.appendChild(el('div', 'muted', (enq.enquiry_type === 'credit' ? 'Credit request' : 'Bulk enquiry') + (enq.phone ? ' · ' + enq.phone : '') + (enq.email ? ' · ' + enq.email : '')));
      if (enq.message) card.appendChild(el('p', null, enq.message));
      if (enq.order_id) card.appendChild(el('div', 'muted', 'Order: ' + enq.order_id));
      const select = el('select', 'input');
      ['new', 'reviewed', 'approved', 'declined'].forEach((s) => {
        const opt = el('option', null, s);
        opt.value = s;
        if (s === enq.status) opt.selected = true;
        select.appendChild(opt);
      });
      select.addEventListener('change', async () => {
        try {
          await adminApi('/admin/enquiries/' + encodeURIComponent(enq.enquiry_id), {
            method: 'PATCH',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ status: select.value })
          });
          enq.status = select.value;
          toast('Enquiry marked ' + select.value);
        } catch (e) { toast(e.message); }
      });
      card.appendChild(select);
      box.appendChild(card);
    });
  } catch (e) {
    errorBox(box, 'Could not load enquiries: ' + e.message, () => loadAdminEnquiries(box));
  }
}

/* init */
renderAuthChip();
renderCartBadges();
refreshSession();
loadPersistedCart();
setView('home');









