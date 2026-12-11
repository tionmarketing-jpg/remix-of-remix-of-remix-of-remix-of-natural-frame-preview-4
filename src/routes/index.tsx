import { createFileRoute } from "@tanstack/react-router";
import frame from "@/assets/ggs-feed-81-libur-tengah.png.asset.json";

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

async function download() {
  // Inside the editor preview (an iframe) browsers often block downloads: open the HD file in a new tab instead.
  if (window.self !== window.top) {
    window.open(frame.url, "_blank", "noopener");
    return;
  }
  try {
    const res = await fetch(frame.url);
    if (!res.ok) throw new Error(String(res.status));
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "ggs-libur-hari-ini-HD.png";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  } catch {
    window.open(frame.url, "_blank", "noopener");
  }
}

function Index() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-5 bg-background p-4">
      <img
        src={frame.url}
        alt="GGS Feed 81: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026, dalam bingkai kepang pink"
        fetchPriority="high"
        className="aspect-[3/4] w-full max-w-[540px] shadow-poster"
      />
      <button
        type="button"
        onClick={download}
        className="rounded-full bg-rose px-7 py-3 font-semibold text-paper shadow-poster transition hover:opacity-90"
      >
        Download PNG (2160 × 2880, HD)
      </button>
    </main>
  );
}
