// Draws each project's artwork into every element with a data-art attribute.
// Every drawing is generated at the box's real pixel size from a seeded random, so it is the same on each visit.
{
  const ROSE = '#ff8fa3', DUSK = '#8f7aa8', INK = '#f6f0f7';

  const rng = (seed) => {
    let s = seed % 2147483647 || 1;
    return () => (s = s * 16807 % 2147483647) / 2147483647;
  };

  const arts = {
    // wifang: a device radiating from the lower left, channel bars along the floor
    wifang(W, H, r) {
      let o = '';
      const cx = W * 0.18, cy = H * 0.92;
      for (let i = 1; i <= 14; i++) {
        const rad = i * Math.max(W, H) / 13;
        o += `<circle cx="${cx}" cy="${cy}" r="${rad}" fill="none" stroke="${i % 3 ? DUSK : ROSE}" stroke-width="${i % 3 ? 1 : 2}" opacity="${1 - i / 16}" stroke-dasharray="${i % 2 ? 'none' : '2 6'}"/>`;
      }
      const n = Math.max(14, Math.round(W / 26)), bw = W / n;
      for (let i = 0; i < n; i++) {
        const h = (0.08 + r() ** 2 * 0.42) * H;
        o += `<rect x="${i * bw + bw * 0.2}" y="${H - h}" width="${bw * 0.6}" height="${h}" fill="${i % 5 === 2 ? ROSE : DUSK}" opacity="${i % 5 === 2 ? 0.9 : 0.45}"/>`;
      }
      o += `<rect x="${cx - 18}" y="${cy - 34}" width="36" height="46" rx="6" fill="${INK}"/><rect x="${cx - 4}" y="${cy - 52}" width="8" height="20" rx="3" fill="${INK}"/>`;
      return o;
    },

    // wardrive: a winding drive route with access points heard along the way
    wardrive(W, H, r) {
      let o = '', d = `M ${-20} ${H * 0.7}`, pts = [];
      const steps = 6;
      for (let i = 1; i <= steps; i++) {
        const x = (W + 40) * i / steps - 20, y = H * (0.2 + r() * 0.6);
        const px = x - W / steps / 2;
        d += ` S ${px} ${y} ${x} ${y}`;
        pts.push([x, y]);
      }
      for (let i = 0; i < 70; i++) {
        const p = pts[Math.floor(r() * pts.length)];
        const x = p[0] - r() * W / steps, y = p[1] + (r() - 0.5) * H * 0.5, s = 2 + r() ** 3 * 14;
        const open = r() < 0.15;
        o += `<circle cx="${x}" cy="${y}" r="${s}" fill="${open ? ROSE : 'none'}" stroke="${open ? 'none' : DUSK}" opacity="${open ? 0.9 : 0.6}"/>`;
      }
      o += `<path d="${d}" fill="none" stroke="#120a16" stroke-width="16" stroke-linecap="round"/>`;
      o += `<path d="${d}" fill="none" stroke="${INK}" stroke-width="3" stroke-dasharray="14 10" stroke-linecap="round"/>`;
      const e = pts[pts.length - 2];
      o += `<circle cx="${e[0]}" cy="${e[1]}" r="9" fill="${ROSE}" stroke="${INK}" stroke-width="3"/>`;
      return o;
    },

    // techscan: sites linked into a crawl graph, a few lit up as matches
    techscan(W, H, r) {
      const n = Math.round(Math.min(90, W * H / 3200)), nodes = [];
      for (let i = 0; i < n; i++) nodes.push([16 + r() * (W - 32), 16 + r() * (H - 32), r() < 0.14]);
      let o = '';
      nodes.forEach((a, i) => {
        const near = nodes.map((b, j) => [Math.hypot(a[0] - b[0], a[1] - b[1]), j]).sort((x, y) => x[0] - y[0]).slice(1, 3);
        near.forEach(([, j]) => {
          const b = nodes[j], lit = a[2] && b[2];
          o += `<line x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="${lit ? ROSE : DUSK}" stroke-width="${lit ? 2 : 1}" opacity="${lit ? 0.9 : 0.4}"/>`;
        });
      });
      nodes.forEach(([x, y, lit]) => {
        o += lit
          ? `<circle cx="${x}" cy="${y}" r="7" fill="${ROSE}"/><circle cx="${x}" cy="${y}" r="13" fill="none" stroke="${ROSE}" opacity="0.5"/>`
          : `<circle cx="${x}" cy="${y}" r="3.5" fill="${INK}" opacity="0.7"/>`;
      });
      return o;
    },

    // comet: a head of light trailing blocks that shrink and fade
    comet(W, H, r) {
      let o = '';
      for (let i = 0; i < 60; i++) o += `<circle cx="${r() * W}" cy="${r() * H}" r="${r() < 0.1 ? 1.6 : 0.9}" fill="${INK}" opacity="${0.3 + r() * 0.5}"/>`;
      const hx = W * 0.78, hy = H * 0.3, tx = W * 0.02, ty = H * 0.9;
      for (let i = 0; i < 46; i++) {
        const t = i / 46, s = 30 * (1 - t) ** 1.4 + 3;
        const x = hx + (tx - hx) * t + (r() - 0.5) * 70 * t, y = hy + (ty - hy) * t + (r() - 0.5) * 70 * t;
        o += `<rect x="${x - s / 2}" y="${y - s / 2}" width="${s}" height="${s}" fill="${i % 4 ? DUSK : ROSE}" opacity="${(1 - t) * 0.9}" transform="rotate(${(r() - 0.5) * 30} ${x} ${y})"/>`;
      }
      o += `<circle cx="${hx}" cy="${hy}" r="${Math.min(W, H) * 0.2}" fill="url(#glow)"/><circle cx="${hx}" cy="${hy}" r="22" fill="${INK}"/>`;
      return `<defs><radialGradient id="glow"><stop offset="0" stop-color="${ROSE}" stop-opacity=".7"/><stop offset="1" stop-color="${ROSE}" stop-opacity="0"/></radialGradient></defs>` + o;
    },

    // enchant-crack: a 32-bit seed per row; the 16 known bits are filled, the searched half is outlined
    enchant(W, H, r) {
      const cell = Math.max(4, Math.min(22, (W - 32) / 41)), gap = cell * 0.28, cols = 32;
      const gw = cols * (cell + gap) - gap, rows = Math.floor((H - 24) / (cell + gap));
      const ox = (W - gw) / 2, oy = (H - rows * (cell + gap) + gap) / 2, hit = Math.floor(rows * 0.6);
      const known = Array.from({ length: 16 }, () => r() < 0.5);
      const answer = Array.from({ length: 16 }, () => r() < 0.5);
      let o = '';
      for (let y = 0; y < rows; y++) {
        for (let x = 0; x < cols; x++) {
          const px = ox + x * (cell + gap) + (x >= 16 ? gap : 0), py = oy + y * (cell + gap);
          if (x < 16) {
            o += `<rect x="${px}" y="${py}" width="${cell}" height="${cell}" rx="2" fill="${known[x] ? INK : 'none'}" stroke="${INK}" opacity="${known[x] ? 0.8 : 0.3}"/>`;
          } else {
            const on = y === hit ? answer[x - 16] : r() < 0.5;
            o += `<rect x="${px}" y="${py}" width="${cell}" height="${cell}" rx="2" fill="${on ? (y === hit ? ROSE : DUSK) : 'none'}" stroke="${y === hit ? ROSE : DUSK}" opacity="${y === hit ? 1 : 0.35}"/>`;
          }
        }
      }
      const hy = oy + hit * (cell + gap) - gap;
      o += `<rect x="${ox + 16 * (cell + gap) - gap / 2}" y="${hy}" width="${16 * (cell + gap) + gap}" height="${cell + gap * 2}" rx="4" fill="none" stroke="${ROSE}" stroke-width="2"/>`;
      return o;
    },

    // bluemap-scrape: a top-down tile pyramid; rendered tiles split into smaller ones, finds marked in rose
    bluemap(W, H, r) {
      let o = '';
      const size = Math.max(40, Math.min(W, H) / 3.2);
      const split = (x, y, s, depth) => {
        if (r() > 0.55 + depth * 0.1 && depth < 3 && s > 12) {
          const h = s / 2;
          split(x, y, h, depth + 1); split(x + h, y, h, depth + 1); split(x, y + h, h, depth + 1); split(x + h, y + h, h, depth + 1);
          return;
        }
        const rendered = r() < 0.75;
        o += `<rect x="${x + 1.5}" y="${y + 1.5}" width="${s - 3}" height="${s - 3}" rx="2" fill="${rendered ? DUSK : 'none'}" fill-opacity="${0.12 + depth * 0.1}" stroke="${DUSK}" stroke-opacity="${rendered ? 0.6 : 0.25}"/>`;
        if (rendered && depth >= 2 && r() < 0.18) {
          const cx = x + s / 2, cy = y + s / 2, m = Math.min(7, s / 3);
          o += `<path d="M${cx} ${cy - m} L${cx + m} ${cy} L${cx} ${cy + m} L${cx - m} ${cy} Z" fill="${r() < 0.5 ? ROSE : INK}"/>`;
        }
      };
      const ox = (W % size) / 2 - size / 2, oy = (H % size) / 2 - size / 2;
      for (let y = oy; y < H; y += size) for (let x = ox; x < W; x += size) split(x, y, size, 0);
      return o;
    },

    // mdm-flatpak: parallel downloads as progress bars running into a package
    mdm(W, H, r) {
      let o = '';
      const rows = Math.max(5, Math.floor(H / 34)), rh = H / rows, bx = W * 0.72, bw = Math.min(W * 0.2, H * 0.5);
      for (let i = 0; i < rows; i++) {
        const y = i * rh + rh / 2, len = bx - 24 - W * 0.06, fill = 0.15 + r() * 0.85, done = fill > 0.93;
        o += `<rect x="${W * 0.06}" y="${y - 5}" width="${len}" height="10" rx="5" fill="${DUSK}" opacity=".25"/>`;
        o += `<rect x="${W * 0.06}" y="${y - 5}" width="${len * (done ? 1 : fill)}" height="10" rx="5" fill="${done ? ROSE : DUSK}" opacity="${done ? 0.95 : 0.8}"/>`;
      }
      const by = H / 2 - bw / 2;
      o += `<rect x="${bx}" y="${by + bw * 0.18}" width="${bw}" height="${bw * 0.82}" rx="8" fill="#120a16" stroke="${INK}" stroke-width="2.5"/>`;
      o += `<path d="M${bx} ${by + bw * 0.18} L${bx + bw * 0.14} ${by} L${bx + bw * 0.86} ${by} L${bx + bw} ${by + bw * 0.18}" fill="none" stroke="${INK}" stroke-width="2.5" stroke-linejoin="round"/>`;
      const ax = bx + bw / 2, ay = by + bw * 0.34, al = bw * 0.38;
      o += `<path d="M${ax} ${ay} L${ax} ${ay + al} M${ax - al * 0.4} ${ay + al * 0.6} L${ax} ${ay + al} L${ax + al * 0.4} ${ay + al * 0.6}" fill="none" stroke="${ROSE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>`;
      return o;
    }
  };

  const seeds = { wifang: 7, wardrive: 41, techscan: 1234, comet: 99, enchant: 2024, bluemap: 77, mdm: 512 };

  for (const box of document.querySelectorAll('[data-art]')) {
    const key = box.dataset.art, make = arts[key];
    if (!make) continue;
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('aria-hidden', 'true');
    box.appendChild(svg);
    const draw = () => {
      const W = box.clientWidth, H = box.clientHeight;
      if (!W || !H) return;
      svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
      svg.innerHTML = make(W, H, rng(seeds[key]));
    };
    const ro = new ResizeObserver(draw);
    ro.observe(box);
  }
}
