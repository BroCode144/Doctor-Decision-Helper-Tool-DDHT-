import { useEffect, useRef } from "react";

/**
 * Sign-in page background: a grid of small dots and plus signs.
 * Near the mouse they glide away and turn red, then ease back into place.
 * Draws once (no movement) when the device asks for reduced motion.
 */
export default function DotField({ gap = 30, radius = 150 }) {
  const ref = useRef(null);

  useEffect(() => {
    const canvas = ref.current;
    const ctx = canvas.getContext("2d");
    const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const mouse = { x: -9999, y: -9999 };
    let points = [];
    let frame = 0;
    let w = 0;
    let h = 0;

    const build = () => {
      const dpr = window.devicePixelRatio || 1;
      w = canvas.clientWidth;
      h = canvas.clientHeight;
      canvas.width = w * dpr;
      canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      points = [];
      for (let y = gap / 2, row = 0; y < h; y += gap, row += 1) {
        for (let x = gap / 2 + (row % 2) * (gap / 2), col = 0; x < w; x += gap, col += 1) {
          points.push({ ox: x, oy: y, x, y, plus: (row * 7 + col * 3) % 5 === 0 });
        }
      }
    };

    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      for (const p of points) {
        const dx = p.ox - mouse.x;
        const dy = p.oy - mouse.y;
        const d = Math.hypot(dx, dy);
        const near = d < radius ? 1 - d / radius : 0;
        // push away from the cursor, then spring back to the home position
        const tx = p.ox + (d ? (dx / d) * near * 28 : 0);
        const ty = p.oy + (d ? (dy / d) * near * 28 : 0);
        p.x += (tx - p.x) * 0.12;
        p.y += (ty - p.y) * 0.12;
        // grey at rest, red near the cursor
        const alpha = 0.14 + near * 0.8;
        ctx.strokeStyle = ctx.fillStyle = `rgba(${near > 0.05 ? "229,40,58" : "255,255,255"},${alpha})`;
        if (p.plus) {
          const s = 3.5 + near * 2;
          ctx.lineWidth = 1.3;
          ctx.beginPath();
          ctx.moveTo(p.x - s, p.y);
          ctx.lineTo(p.x + s, p.y);
          ctx.moveTo(p.x, p.y - s);
          ctx.lineTo(p.x, p.y + s);
          ctx.stroke();
        } else {
          ctx.beginPath();
          ctx.arc(p.x, p.y, 1.3 + near * 1.6, 0, Math.PI * 2);
          ctx.fill();
        }
      }
      if (!still) frame = requestAnimationFrame(draw);
    };

    const move = (e) => {
      const r = canvas.getBoundingClientRect();
      mouse.x = e.clientX - r.left;
      mouse.y = e.clientY - r.top;
    };
    const leave = () => {
      mouse.x = -9999;
      mouse.y = -9999;
    };
    const resize = () => {
      build();
      if (still) draw();
    };

    build();
    draw();
    // refill the grid whenever the page grows or shrinks (not only on window resize)
    const ro = new ResizeObserver(resize);
    ro.observe(canvas);
    window.addEventListener("pointermove", move);
    document.addEventListener("pointerleave", leave);
    return () => {
      cancelAnimationFrame(frame);
      ro.disconnect();
      window.removeEventListener("pointermove", move);
      document.removeEventListener("pointerleave", leave);
    };
  }, [gap, radius]);

  return <canvas ref={ref} className="absolute inset-0 h-full w-full" aria-hidden="true" />;
}

/** Background behind a public page (sign-in, doctor sign-up): black, a thin red line on top,
 * and grey dots that move away from the mouse and turn red. No colour glows. */
export function MovingBackground() {
  return (
    <div className="pointer-events-none absolute inset-0 overflow-hidden" aria-hidden="true">
      <div className="absolute inset-x-0 top-0 h-1 bg-brand-600" />
      <DotField />
    </div>
  );
}
