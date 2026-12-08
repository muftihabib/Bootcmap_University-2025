/* Shared helpers for the project dashboards (Chart.js 4 required). */
(function () {
  const css = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const C = {
    s: [1, 2, 3, 4, 5, 6, 7, 8].map((i) => css('--s' + i)),
    text: css('--text'), text2: css('--text2'), grid: css('--grid'), surface: css('--surface'),
    lo: css('--seq-lo'), hi: css('--seq-hi')
  };
  window.C = C;
  // Re-render on OS theme change so chart colours stay correct.
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => location.reload());

  const fmt = {
    int: (v) => Number(v).toLocaleString('en-US', { maximumFractionDigits: 0 }),
    dec: (v, d = 1) => Number(v).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d }),
    short: (v) => {
      const a = Math.abs(v);
      if (a >= 1e9) return (v / 1e9).toFixed(1).replace(/\.0$/, '') + 'B';
      if (a >= 1e6) return (v / 1e6).toFixed(1).replace(/\.0$/, '') + 'M';
      if (a >= 1e3) return (v / 1e3).toFixed(1).replace(/\.0$/, '') + 'k';
      return String(Math.round(v * 10) / 10);
    },
    pct: (v, d = 1) => Number(v).toFixed(d) + '%'
  };
  window.fmt = fmt;
  window.histLabels = (h) => h.counts.map((_, i) => fmt.short(h.edges[i]) + '–' + fmt.short(h.edges[i + 1]));
  const esc = (v) => String(v).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  window.esc = esc;

  /* value labels at the end of bars (selective: used for short bar charts) */
  const valueLabels = {
    id: 'valueLabels',
    afterDatasetsDraw(chart, _a, opts) {
      if (!opts || !opts.show) return;
      const { ctx } = chart; const horiz = chart.options.indexAxis === 'y';
      ctx.save(); ctx.fillStyle = C.text2; ctx.font = '12px system-ui, sans-serif';
      chart.data.datasets.forEach((ds, di) => {
        if (chart.data.datasets.length > 1 && !opts.multi) return;
        const meta = chart.getDatasetMeta(di); if (meta.hidden) return;
        meta.data.forEach((bar, i) => {
          const v = ds.data[i]; if (v == null) return;
          const t = opts.format ? opts.format(v) : fmt.short(v);
          if (horiz) { ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(t, bar.x + 6, bar.y); }
          else { ctx.textAlign = 'center'; ctx.textBaseline = 'bottom'; ctx.fillText(t, bar.x, bar.y - 4); }
        });
      });
      ctx.restore();
    }
  };
  Chart.register(valueLabels);
  Chart.defaults.font.family = 'system-ui, -apple-system, "Segoe UI", Roboto, sans-serif';
  Chart.defaults.color = C.text2;
  Chart.defaults.borderColor = C.grid;
  Chart.defaults.maintainAspectRatio = false;
  Chart.defaults.animation = { duration: 350 };

  const tip = {
    backgroundColor: C.surface, titleColor: C.text, bodyColor: C.text2, borderColor: C.grid, borderWidth: 1,
    padding: 10, cornerRadius: 8, boxPadding: 4
  };

  /* Create a chart in a .card; adds a "Table" toggle so identity is never colour-only. */
  window.mk = function (canvasId, cfg, opts = {}) {
    const el = document.getElementById(canvasId);
    cfg.options = cfg.options || {};
    const o = cfg.options; o.plugins = o.plugins || {};
    o.plugins.tooltip = Object.assign({}, tip, o.plugins.tooltip || {});
    const multi = (cfg.data.datasets || []).length > 1 || cfg.type === 'doughnut' || cfg.type === 'pie';
    o.plugins.legend = Object.assign({ display: multi, position: 'bottom', labels: { usePointStyle: true, boxWidth: 8, boxHeight: 8, padding: 14 } }, o.plugins.legend || {});
    if (cfg.type === 'bar') {
      (cfg.data.datasets || []).forEach((d) => { d.borderRadius = d.borderRadius ?? 4; d.maxBarThickness = d.maxBarThickness ?? 34; d.borderSkipped = false; });
    }
    if (cfg.type === 'line') {
      (cfg.data.datasets || []).forEach((d) => { d.borderWidth = 2; d.pointRadius = d.pointRadius ?? 0; d.pointHoverRadius = 5; d.tension = d.tension ?? .25; });
    }
    if (cfg.type === 'doughnut') { o.cutout = o.cutout || '58%'; (cfg.data.datasets || []).forEach((d) => { d.borderColor = C.surface; d.borderWidth = 2; }); }
    const chart = new Chart(el, cfg);
    if (!opts.noTable && cfg.type !== 'scatter') addTable(el, chart);
    return chart;
  };

  function addTable(canvas, chart) {
    const card = canvas.closest('.card'); if (!card) return;
    const btn = document.createElement('button'); btn.className = 'tbtn'; btn.textContent = 'Table'; btn.type = 'button';
    const wrap = document.createElement('div'); wrap.className = 'tblwrap'; wrap.hidden = true;
    card.appendChild(btn); card.appendChild(wrap);
    btn.onclick = () => {
      const show = wrap.hidden; wrap.hidden = !show; canvas.parentElement.hidden = show; btn.textContent = show ? 'Chart' : 'Table';
      if (show) {
        const d = chart.data; const labels = d.labels || [];
        let h = '<table><thead><tr><th></th>' + d.datasets.map((s) => '<th class="n">' + esc(s.label || 'Value') + '</th>').join('') + '</tr></thead><tbody>';
        labels.forEach((l, i) => { h += '<tr><td>' + esc(l) + '</td>' + d.datasets.map((s) => '<td class="n">' + (s.data[i] == null ? '' : fmt.int(s.data[i]) === 'NaN' ? s.data[i] : (Math.abs(s.data[i]) < 100 && s.data[i] % 1 ? s.data[i] : fmt.int(s.data[i]))) + '</td>').join('') + '</tr>'; });
        wrap.innerHTML = h + '</tbody></table>';
      }
    };
  }

  window.kpis = function (id, items) {
    document.getElementById(id).innerHTML = items.map((k) =>
      '<div class="kpi"><div class="l">' + k.l + '</div><div class="v">' + k.v + '</div>' + (k.s ? '<div class="s">' + k.s + '</div>' : '') + '</div>').join('');
  };
  window.qa = function (id, items) {
    document.getElementById(id).innerHTML = items.map((x) =>
      '<div class="item"><div class="q">' + x[0] + '</div><div class="a">' + x[1] + '</div></div>').join('');
  };
  /* generic sortable table: cols = [{h, k (index), n (numeric), f (formatter)}] */
  window.table = function (id, cols, rows, opts = {}) {
    const el = document.getElementById(id); let sortCol = opts.sort ?? null, dir = opts.dir ?? -1; let data = rows.slice();
    function draw() {
      if (sortCol != null) data.sort((a, b) => { const x = a[sortCol], y = b[sortCol]; return (typeof x === 'number' ? x - y : String(x).localeCompare(String(y))) * dir; });
      el.innerHTML = '<table><thead><tr>' + cols.map((c, i) => '<th class="sortable' + (c.n ? ' n' : '') + '" data-i="' + i + '">' + c.h + (sortCol === i ? (dir < 0 ? ' ↓' : ' ↑') : '') + '</th>').join('') +
        '</tr></thead><tbody>' + data.map((r) => '<tr>' + cols.map((c, i) => '<td class="' + (c.n ? 'n' : '') + '">' + (c.f ? c.f(r[i], r) : esc(r[i])) + '</td>').join('') + '</tr>').join('') + '</tbody></table>';
      el.querySelectorAll('th').forEach((th) => th.onclick = () => { const i = +th.dataset.i; if (sortCol === i) dir = -dir; else { sortCol = i; dir = cols[i].n ? -1 : 1; } draw(); });
    }
    draw();
    return { set(r) { data = r.slice(); draw(); } };
  };
  window.seg = function (id, options, onPick, initial = 0) {
    const el = document.getElementById(id); el.className = 'seg';
    el.innerHTML = options.map((o, i) => '<button type="button" data-i="' + i + '">' + o[1] + '</button>').join('');
    const set = (i) => { el.querySelectorAll('button').forEach((b, j) => b.classList.toggle('on', i === j)); onPick(options[i][0]); };
    el.querySelectorAll('button').forEach((b) => b.onclick = () => set(+b.dataset.i));
    set(initial);
  };
  /* sequential colour between light and dark steps (t in 0..1) */
  window.seqColor = function (t) {
    const p = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
    const a = p(C.lo.length === 7 ? C.lo : '#cce3fd'), b = p(C.hi.length === 7 ? C.hi : '#0e3d7e');
    return 'rgb(' + a.map((v, i) => Math.round(v + (b[i] - v) * t)).join(',') + ')';
  };
  window.axis = function (title, extra = {}) {
    return Object.assign({ title: title ? { display: true, text: title, color: C.text2 } : undefined, grid: { color: C.grid }, border: { display: false } }, extra);
  };
})();
