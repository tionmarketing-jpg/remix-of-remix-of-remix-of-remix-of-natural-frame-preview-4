import { createFileRoute } from "@tanstack/react-router";
import frame from "@/assets/salon_frame.png.asset.json";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "GGS Hair Studio — Hari Ini Libur" },
      { name: "description", content: "GGS Hair Studio libur hari ini, buka kembali Sabtu, 12 Desember 2026." },
      { property: "og:title", content: "GGS Hair Studio — Hari Ini Libur" },
      { property: "og:description", content: "Buka kembali Sabtu, 12 Desember 2026." },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
    ],
  }),
  component: Index,
});

function Index() {
  return (
    <main className="flex min-h-screen items-center justify-center bg-background p-4">
      <div
        className="relative aspect-[1088/1440] w-full max-w-[540px] overflow-hidden shadow-poster"
        style={{ containerType: "inline-size" }}
      >
        <img src={frame.url} alt="" fetchPriority="high" className="absolute inset-0 h-full w-full object-cover" />
        <div className="absolute left-[17%] right-[17%] top-[13%] flex flex-col items-center rounded-[3cqw] bg-paper/90 px-[5cqw] py-[5cqw] text-center text-ink">
          <p className="font-display text-[6.5cqw] font-semibold leading-none">GGS Hair Studio</p>
          <p className="mt-[1.5cqw] text-[2.6cqw] uppercase tracking-[0.3em] text-ink-soft">Salon rambut</p>
          <div className="my-[4cqw] h-px w-1/3 bg-ink/30" />
          <h1 className="font-display text-[11cqw] leading-[0.95]">
            Hari ini <em className="text-rose">libur</em>
          </h1>
          <p className="mt-[4cqw] text-[3.4cqw] leading-snug">
            Kami buka lagi besok,
            <br />
            <strong className="font-semibold">Sabtu, 12 Desember 2026</strong>
          </p>
          <p className="mt-[4cqw] font-display text-[3.6cqw] italic text-ink-soft">
            Terima kasih sudah sabar menunggu ya 🤍
          </p>
        </div>
      </div>
    </main>
  );
}
