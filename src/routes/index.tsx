import { createFileRoute } from "@tanstack/react-router";
import beauty from "@/assets/ggs-feed-81-libur-tengah.png.asset.json";
import beautyBaru from "@/assets/ggs-beauty-libur-footer-polos.png.asset.json";
import promo from "@/assets/ggs-promo-weekend-diskon-50.png.asset.json";
import kolab from "@/assets/ggs-beauty-cowok-libur-kolaborasi.png.asset.json";
import cowok from "@/assets/ggs-cowok-libur-latar-foto.png.asset.json";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "GGS — Poster Promo & Libur" },
      { name: "description", content: "Poster libur GGS Beauty dan GGS Cowok, buka kembali Sabtu, 12 Desember 2026." },
      { property: "og:title", content: "GGS — Poster Promo & Libur" },
      { property: "og:description", content: "Buka kembali Sabtu, 12 Desember 2026." },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: Index,
});

const POSTERS = [
  { label: "Promo Weekend Diskon 50%", src: promo.url, file: "ggs-promo-weekend-diskon-50-HD.png", alt: "GGS Beauty dan GGS Barber: spesial weekend Sabtu & Minggu, diskon 50% all treatment dari harga normal, 12 – 13 Desember 2026, booking sebelum penuh" },
  { label: "GGS Beauty", src: beauty.url, file: "ggs-beauty-libur-hari-ini-HD.png", alt: "GGS Beauty: Hari Ini Libur dalam bingkai kepang pink, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "GGS Beauty Identitas Baru", src: beautyBaru.url, file: "ggs-beauty-libur-identitas-HD.png", alt: "GGS Beauty Salon & Spa: Hari Ini Libur dengan header dan footer pink, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "GGS Beauty × GGS Cowok", src: kolab.url, file: "ggs-beauty-cowok-libur-kolaborasi-HD.png", alt: "Poster kolaborasi GGS Beauty dan GGS Barber: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "GGS Cowok", src: cowok.url, file: "ggs-cowok-libur-hari-ini-HD.png", alt: "GGS Barber Hairstudio: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026" },
];

async function download(src: string, file: string) {
  // Inside the editor preview (an iframe) browsers often block downloads: open the HD file in a new tab instead.
  if (window.self !== window.top) {
    window.open(src, "_blank", "noopener");
    return;
  }
  try {
    const res = await fetch(src);
    if (!res.ok) throw new Error(String(res.status));
    const url = URL.createObjectURL(await res.blob());
    const a = document.createElement("a");
    a.href = url;
    a.download = file;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  } catch {
    window.open(src, "_blank", "noopener");
  }
}

function Index() {
  return (
    <main className="flex min-h-screen flex-wrap items-start justify-center gap-10 bg-background p-4 py-10">
      {POSTERS.map((p, i) => (
        <section key={p.label} className="flex w-full max-w-[540px] flex-col items-center gap-4">
          <h2 className="font-display text-xl font-semibold text-ink">{p.label}</h2>
          <img src={p.src} alt={p.alt} fetchPriority={i === 0 ? "high" : "auto"} className="aspect-[3/4] w-full shadow-poster" />
          <button
            type="button"
            onClick={() => download(p.src, p.file)}
            className="rounded-full bg-rose px-7 py-3 font-semibold text-paper shadow-poster transition hover:opacity-90"
          >
            Download PNG {p.label} (2160 × 2880, HD)
          </button>
        </section>
      ))}
    </main>
  );
}
