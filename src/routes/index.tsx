import { createFileRoute } from "@tanstack/react-router";
import frame from "@/assets/ggs-feed-81-libur-hari-ini.png.asset.json";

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
      <img
        src={frame.url}
        alt="GGS Feed 81: Hari Ini Libur, besok buka kembali Sabtu, 12 Desember 2026, dalam bingkai kepang pink"
        fetchPriority="high"
        className="aspect-[3/4] w-full max-w-[540px] shadow-poster"
      />
    </main>
  );
}
