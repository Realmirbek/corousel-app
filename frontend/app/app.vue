<template>
  <div class="app">
    <aside class="sidebar">
      <div class="sidebar-logo">
        <span class="logo-icon">⬡</span>
        <span class="logo-text">Carousel<span class="logo-accent">AI</span></span>
      </div>

      <nav class="sidebar-nav">
        <div class="nav-section-label">Главное</div>
        <NuxtLink to="/" class="nav-item">
          <span class="nav-icon">▦</span> Карусели
        </NuxtLink>
        <NuxtLink to="/create" class="nav-item">
          <span class="nav-icon">✦</span> Создать
        </NuxtLink>
      </nav>

      <div class="sidebar-bottom">
        <NuxtLink to="/create" class="btn-create-sidebar">
          + Новая карусель
        </NuxtLink>
      </div>
    </aside>

    <main class="main-content">
      <NuxtPage />
    </main>
  </div>
</template>

<style>
@import url('https://fonts.googleapis.com/css2?family=Cabinet+Grotesk:wght@400;500;700;800;900&family=Instrument+Sans:wght@400;500;600&display=swap');

:root {
  --bg: #0a0a0f;
  --bg2: #111118;
  --bg3: #1a1a24;
  --border: #ffffff12;
  --border2: #ffffff20;
  --text: #f0f0f5;
  --text2: #9090a8;
  --text3: #606078;
  --accent: #7c5cfc;
  --accent2: #a78bfa;
  --green: #22d3a0;
  --red: #ff5f5f;
  --yellow: #fbbf24;
  --radius: 16px;
  --radius-sm: 10px;
  --sidebar-w: 220px;
}

* { margin: 0; padding: 0; box-sizing: border-box; }

body {
  font-family: 'Instrument Sans', sans-serif;
  background: var(--bg);
  color: var(--text);
  min-height: 100vh;
}

h1, h2, h3, h4 {
  font-family: 'Cabinet Grotesk', sans-serif;
  font-weight: 800;
}

.app {
  display: flex;
  min-height: 100vh;
}

/* Сайдбар */
.sidebar {
  width: var(--sidebar-w);
  background: var(--bg2);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  padding: 24px 16px;
  position: fixed;
  top: 0;
  left: 0;
  height: 100vh;
  z-index: 100;
}

.sidebar-logo {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 0 8px;
  margin-bottom: 32px;
}

.logo-icon { font-size: 22px; color: var(--accent); }
.logo-text { font-family: 'Cabinet Grotesk', sans-serif; font-weight: 900; font-size: 18px; color: var(--text); letter-spacing: -0.5px; }
.logo-accent { color: var(--accent2); }

.sidebar-nav { display: flex; flex-direction: column; gap: 2px; flex: 1; }

.nav-section-label {
  font-size: 10px;
  font-weight: 700;
  color: var(--text3);
  letter-spacing: 1.5px;
  padding: 0 10px;
  margin-bottom: 6px;
  margin-top: 8px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  border-radius: var(--radius-sm);
  color: var(--text2);
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.2s;
}

.nav-item:hover { background: var(--bg3); color: var(--text); }
.nav-item.router-link-active { background: #7c5cfc20; color: var(--accent2); }

.nav-icon { font-size: 16px; width: 20px; text-align: center; }

.sidebar-bottom { padding-top: 16px; border-top: 1px solid var(--border); }

.btn-create-sidebar {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  padding: 11px;
  background: var(--accent);
  color: white;
  border-radius: var(--radius-sm);
  text-decoration: none;
  font-size: 14px;
  font-weight: 600;
  transition: all 0.2s;
}

.btn-create-sidebar:hover { background: var(--accent2); box-shadow: 0 4px 20px #7c5cfc40; }

/* Основной контент */
.main-content {
  flex: 1;
  margin-left: var(--sidebar-w);
  padding: 40px 40px;
  max-width: calc(1280px + var(--sidebar-w));
}

/* Глобальные кнопки */
.btn {
  padding: 10px 20px; border: none; border-radius: var(--radius-sm); cursor: pointer;
  font-size: 14px; font-weight: 600; font-family: 'Instrument Sans', sans-serif;
  transition: all 0.2s; display: inline-flex; align-items: center; gap: 6px;
}
.btn:hover { transform: translateY(-1px); }
.btn:disabled { opacity: 0.5; cursor: not-allowed; transform: none; }
.btn-primary { background: var(--accent); color: white; }
.btn-primary:hover { background: var(--accent2); box-shadow: 0 4px 20px #7c5cfc40; }
.btn-secondary { background: var(--bg3); color: var(--text2); border: 1px solid var(--border2); }
.btn-secondary:hover { color: var(--text); }
.btn-danger { background: #ff5f5f20; color: var(--red); border: 1px solid #ff5f5f30; }
.btn-danger:hover { background: #ff5f5f30; }
.btn-success { background: #22d3a020; color: var(--green); border: 1px solid #22d3a030; }
.btn-success:hover { background: #22d3a030; }

.card { background: var(--bg2); border: 1px solid var(--border); border-radius: var(--radius); padding: 24px; }

.badge { display: inline-flex; align-items: center; gap: 4px; padding: 4px 10px; border-radius: 20px; font-size: 12px; font-weight: 600; }
.badge-draft { background: #ffffff10; color: var(--text3); }
.badge-generating { background: #fbbf2420; color: var(--yellow); }
.badge-ready { background: #22d3a020; color: var(--green); }
.badge-failed { background: #ff5f5f20; color: var(--red); }

input, textarea, select {
  width: 100%; padding: 12px 16px; background: var(--bg3); border: 1px solid var(--border2);
  border-radius: var(--radius-sm); color: var(--text); font-size: 14px;
  font-family: 'Instrument Sans', sans-serif; outline: none; transition: border 0.2s;
}
input:focus, textarea:focus, select:focus { border-color: var(--accent); box-shadow: 0 0 0 3px #7c5cfc20; }
input::placeholder, textarea::placeholder { color: var(--text3); }
select option { background: var(--bg3); }

label { display: block; font-size: 13px; font-weight: 600; margin-bottom: 8px; color: var(--text2); }
.form-group { margin-bottom: 20px; }

/* Мобилка */
@media (max-width: 768px) {
  .sidebar { transform: translateX(-100%); }
  .main-content { margin-left: 0; padding: 20px; }
}
</style>