import { useState } from "react";
import { createFileRoute } from "@tanstack/react-router";
import harga1 from "@/assets/ggs-harga-promo-bersama-1-nail.png.asset.json";
import harga2 from "@/assets/ggs-harga-promo-bersama-2-hair.png.asset.json";
import harga3 from "@/assets/ggs-harga-promo-bersama-3-colour.png.asset.json";
import harga4 from "@/assets/ggs-harga-promo-bersama-4-treatment.png.asset.json";
import harga5 from "@/assets/ggs-harga-promo-bersama-5-massage.png.asset.json";
import harga6 from "@/assets/ggs-harga-promo-bersama-6-body.png.asset.json";
import harga7 from "@/assets/ggs-harga-promo-bersama-7-paket-anak.png.asset.json";
import hargaCowok1 from "@/assets/ggs-harga-promo-cowok-1-hair-cut-20.png.asset.json";
import hargaCowok2 from "@/assets/ggs-harga-promo-cowok-2-paket-20.png.asset.json";
import beauty from "@/assets/ggs-feed-81-libur-tengah.png.asset.json";
import beautyBaru from "@/assets/ggs-beauty-libur-footer-polos.png.asset.json";
import promo from "@/assets/ggs-promo-weekend-beauty-50-barber-potong-20.png.asset.json";
import syarat from "@/assets/ggs-promo-weekend-syarat-foto-kuku-pijat.png.asset.json";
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

type Poster = { label: string; src: string; file: string; alt: string };

const PROMO: Poster[] = [
  { label: "Poster Promo", src: promo.url, file: "ggs-promo-weekend-diskon-50-HD.png", alt: "GGS Beauty dan GGS Barber: spesial weekend Sabtu & Minggu, Beauty all treatment diskon 50%, Barber potong rambut diskon 20% dan lainnya 50%, dari harga normal, 12 – 13 Desember 2026, booking sebelum penuh" },
  { label: "Syarat Promo", src: syarat.url, file: "ggs-promo-weekend-syarat-booking-h1-HD.png", alt: "GGS Beauty dan GGS Barber, syarat promo weekend 12 – 13 Desember 2026: wajib booking H-1, sehari sebelum treatment. Sudah booking H-1 promo berlaku, baru booking di lokasi promo tidak berlaku" },
];

const HARGA_BEAUTY: Poster[] = [
  { label: "Nail", src: harga1.url, file: "ggs-beauty-harga-promo-1-nail-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Nail: harga normal dicoret dan harga diskon 50%" },
  { label: "Hair", src: harga2.url, file: "ggs-beauty-harga-promo-2-hair-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Hair: harga normal dicoret dan harga diskon 50%" },
  { label: "Colour", src: harga3.url, file: "ggs-beauty-harga-promo-3-colour-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Colour: harga normal dicoret dan harga diskon 50%" },
  { label: "Treatment", src: harga4.url, file: "ggs-beauty-harga-promo-4-treatment-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Treatment: harga normal dicoret dan harga diskon 50%" },
  { label: "Massage", src: harga5.url, file: "ggs-beauty-harga-promo-5-massage-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Massage: harga normal dicoret dan harga diskon 50%" },
  { label: "Body", src: harga6.url, file: "ggs-beauty-harga-promo-6-body-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Body: harga normal dicoret dan harga diskon 50%" },
  { label: "Paket & Anak", src: harga7.url, file: "ggs-beauty-harga-promo-7-paket-anak-HD.png", alt: "GGS Beauty harga promo weekend 12 – 13 Desember 2026, Paket & Anak: harga normal dicoret dan harga diskon 50%" },
];

const HARGA_COWOK: Poster[] = [
  { label: "Hair Cut & Addition", src: hargaCowok1.url, file: "ggs-cowok-harga-promo-1-hair-cut-addition-HD.png", alt: "GGS Barber harga promo weekend 12 – 13 Desember 2026, Hair Cut diskon 20% dan Addition diskon 50%, harga normal dicoret" },
  { label: "Styling & Paket", src: hargaCowok2.url, file: "ggs-cowok-harga-promo-2-styling-paket-HD.png", alt: "GGS Barber harga promo weekend 12 – 13 Desember 2026, Hair Styling diskon 50% dan Paket Ekonomis diskon 20%, harga normal dicoret" },
];

const LIBUR: Poster[] = [
  { label: "GGS Beauty", src: beauty.url, file: "ggs-beauty-libur-hari-ini-HD.png", alt: "GGS Beauty: Hari Ini Libur dalam bingkai kepang pink, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "GGS Beauty Identitas Baru", src: beautyBaru.url, file: "ggs-beauty-libur-identitas-HD.png", alt: "GGS Beauty Salon & Spa: Hari Ini Libur dengan header dan footer pink, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "GGS Beauty × GGS Cowok", src: kolab.url, file: "ggs-beauty-cowok-libur-kolaborasi-HD.png", alt: "Poster kolaborasi GGS Beauty dan GGS Barber: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026" },
  { label: "GGS Cowok", src: cowok.url, file: "ggs-cowok-libur-hari-ini-HD.png", alt: "GGS Barber Hairstudio: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026" },
];

const GROUPS = [
  { label: "Promo Bersama", posters: PROMO },
  { label: "Harga Beauty", posters: HARGA_BEAUTY },
  { label: "Harga Cowok", posters: HARGA_COWOK },
  { label: "Hari Ini Libur", posters: LIBUR },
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

const groupClass = (on: boolean) =>
  `rounded-full px-4 py-2 text-sm font-semibold transition ${on ? "bg-rose text-paper shadow-sm" : "text-ink/70 hover:text-ink"}`;
const tabClass = (on: boolean) =>
  `rounded-full border px-3 py-1.5 text-xs font-semibold transition ${on ? "border-ink bg-ink text-paper" : "border-ink/15 bg-paper text-ink/70 hover:border-ink/40"}`;

function Index() {
  const [group, setGroup] = useState(0);
  const [slide, setSlide] = useState(0);
  const posters = GROUPS[group]?.posters ?? PROMO;
  const p = posters[slide] ?? posters[0];
  if (!p) return null;
  return (
    <main className="flex min-h-screen flex-col items-center gap-5 bg-background p-4 py-8">
      <div role="tablist" aria-label="Jenis poster" className="flex flex-wrap justify-center gap-1 rounded-full border border-rose/20 bg-paper p-1">
        {GROUPS.map((g, i) => (
          <button key={g.label} type="button" role="tab" aria-selected={i === group} onClick={() => { setGroup(i); setSlide(0); }} className={groupClass(i === group)}>
            {g.label}
          </button>
        ))}
      </div>
      <div role="tablist" aria-label="Slide" className="flex max-w-[540px] flex-wrap justify-center gap-1.5">
        {posters.map((x, i) => (
          <button key={x.label} type="button" role="tab" aria-selected={i === slide} onClick={() => setSlide(i)} className={tabClass(i === slide)}>
            {x.label}
          </button>
        ))}
      </div>
      <section className="flex w-full max-w-[540px] flex-col items-center gap-4">
        <img key={p.src} src={p.src} alt={p.alt} fetchPriority="high" className="aspect-[3/4] w-full shadow-poster" />
        <button
          type="button"
          onClick={() => download(p.src, p.file)}
          className="rounded-full bg-rose px-7 py-3 font-semibold text-paper shadow-poster transition hover:opacity-90"
        >
          Download PNG {p.label} (2160 × 2880, HD)
        </button>
      </section>
    </main>
  );
}
